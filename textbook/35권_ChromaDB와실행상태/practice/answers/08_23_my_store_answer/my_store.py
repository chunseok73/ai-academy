# 35권 · 8 실습 23 해답: ChromaDB 저장·검색 함수


def add_chunks(col, source, chunks, vectors):
    col.upsert(ids=[f"{source}#{i:03d}" for i in range(len(chunks))],     # upsert: 다시 넣어도 늘지 않음
               embeddings=vectors, documents=chunks,
               metadatas=[{"source": source, "chunk": i} for i in range(len(chunks))])


def search(col, q_vec, k=3, source=None):
    if col.count() == 0:
        return []
    cond = {"where": {"source": source}} if source else {}
    r = col.query(query_embeddings=[q_vec], n_results=k, include=["documents", "metadatas", "distances"], **cond)
    return [(round(1 - d, 4), doc, meta)
            for doc, meta, d in zip(r["documents"][0], r["metadatas"][0], r["distances"][0])]
