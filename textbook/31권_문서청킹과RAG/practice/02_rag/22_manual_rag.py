# 31권 · 7 실습 22 설비 매뉴얼에 묻는 RAG: 출처(페이지)까지 보여 주기
from rag_lib import DATA, MemoryStore, chat, pdf_chunks, rag_messages

store = MemoryStore(pdf_chunks(DATA / "sample_manual.pdf", size=300, overlap=50))
print("매뉴얼 조각:", len(store.chunks), "개")

for question in ["소켓 접촉 저항의 관리 기준은 얼마이고 얼마나 자주 측정하나요?",
                 "챔버 온도가 125도를 넘으면 어떻게 해야 하나요?"]:
    results = store.search(question, k=3)
    print("=" * 60)
    print("질문:", question)
    print("근거:", [(f"{s:.3f}", f"p.{c['metadata']['page']}") for s, c in results])
    print("답:", chat(rag_messages(question, results)))
