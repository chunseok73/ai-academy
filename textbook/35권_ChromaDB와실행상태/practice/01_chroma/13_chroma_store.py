# 35권 · 8 실습 13 PDF를 ChromaDB에 저장 (수업 10/12 t06_chroma_store.py)
from chroma_lib import DATA, STORE_DIR, embed, open_collection, page_chunks

# (1) 추출 + 청킹
chunks, pages = page_chunks(DATA / "sample_manual.pdf")
print(f"Step1: 추출/청킹 완료 (청크 {len(chunks)}개)")

# (2) 임베딩
vectors = embed(chunks)
print(f"Step2: 임베딩 {len(vectors)}개 (벡터 하나의 숫자 {len(vectors[0])}개)")

# (3) 저장
client, col = open_collection()
if col.count():                                   # 실습을 위해 다시 실행하면 비우고 새로
    client.delete_collection("manual")
    client, col = open_collection()
col.add(
    ids=[f"chunk{i:03d}" for i in range(len(chunks))],
    embeddings=vectors,
    documents=chunks,
    metadatas=[{"source": "sample_manual.pdf", "page": p} for p in pages],
)
print(f"Step3: 저장 완료 (총 {col.count()}개)")
print("\n디스크에 생긴 것:", sorted(x.name if x.is_file() else x.name[:8] + "...(폴더)" for x in STORE_DIR.iterdir()))
print("첫 조각:", col.get(ids=["chunk000"])["documents"][0][:40].replace("\n", " "), "...")
