# 35권 · 8 실습 15 매뉴얼 두 개와 메타데이터 조건 (where)
from chroma_lib import DATA, embed, open_collection, page_chunks

client, col = open_collection()
if col.get(where={"source": "wp3000_manual.pdf"}, limit=1)["ids"]:      # 이미 넣었으면 지우고 다시
    col.delete(where={"source": "wp3000_manual.pdf"})
chunks, pages = page_chunks(DATA / "wp3000_manual.pdf")
col.add(ids=[f"wp{i:03d}" for i in range(len(chunks))], embeddings=embed(chunks), documents=chunks,
        metadatas=[{"source": "wp3000_manual.pdf", "page": p} for p in pages])
for src in ("sample_manual.pdf", "wp3000_manual.pdf"):
    print(f"{src}: {len(col.get(where={'source': src})['ids'])}개")
print("전체:", col.count(), "\n")

q_vec = embed(["LOTO는 언제 부착하나요?"])[0]
conditions = [
    ("조건 없음", {}),
    ("WP-3000만", {"where": {"source": "wp3000_manual.pdf"}}),
    ("3페이지 이후만", {"where": {"page": {"$gte": 3}}}),
    ("본문에 '잔압' 포함", {"where_document": {"$contains": "잔압"}}),
]
for title, cond in conditions:
    r = col.query(query_embeddings=[q_vec], n_results=3, include=["metadatas", "distances"], **cond)
    found = [f"{m['source'][:6]} p{m['page']} {1 - d:.3f}" for m, d in zip(r["metadatas"][0], r["distances"][0])]
    print(f"{title:14} -> {found}")
