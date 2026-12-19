# 35권 · 8 실습 14 저장한 DB에서 찾기 (수업 10/12 t07_vector_search.py)
# 8 실습 13과 다른 프로그램입니다. 임베딩을 다시 만들지 않고 디스크의 DB만 엽니다.
from chroma_lib import TOP_K, embed, open_collection

client, col = open_collection()
if col.count() == 0:
    raise SystemExit("DB가 비어 있습니다. 13_chroma_store.py를 먼저 실행하세요.")
print(f"DB 준비 완료: 청크 {col.count()}개\n")

for question in ["챔버 온도는 몇 도를 넘으면 안 되나요?", "소켓 교체 때 보호구는?", "오늘 점심 메뉴는?"]:
    q_vec = embed([question])[0]
    r = col.query(query_embeddings=[q_vec], n_results=TOP_K, include=["documents", "metadatas", "distances"])
    print(f"[질문] {question}")
    for rank, (chunk, meta, dist) in enumerate(zip(r["documents"][0], r["metadatas"][0], r["distances"][0]), start=1):
        print(f"  {rank}위 (거리 {dist:.4f}, 유사도 {1 - dist:.4f} | {meta['page']}페이지) {chunk.replace(chr(10), ' ')[:34]}...")
