# 32권 · 7 실습 32 검색 결과와 점수 들여다보기 (수업 10/12 t07_vector_search)
from rag_lib import DATA, MemoryStore, pdf_chunks

store = MemoryStore(pdf_chunks(DATA / "sample_manual.pdf", 300, 50))
print(f"DB 준비 완료: 조각 {len(store.chunks)}개")

QUESTIONS = ["챔버 온도는 몇 도를 넘으면 안 되나요?", "소켓 교체 때 보호구는?",
             "핸들러에서 이상한 소리가 나요", "오늘 점심 메뉴는?"]
for q in QUESTIONS:
    print(f"\n[질문] {q}")
    for rank, (score, c) in enumerate(store.search(q, k=3), start=1):
        preview = c["text"].replace("\n", " ")[:38]
        print(f"{rank}위 (유사도 {score:.4f} | {c['metadata']['page']}페이지) {preview}...")
