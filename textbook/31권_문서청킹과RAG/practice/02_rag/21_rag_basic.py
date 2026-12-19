# 31권 · 7 실습 21 RAG 없이 vs RAG로 묻기(수업 t12_rag, t13_rag_pdf의 질문)
from rag_lib import DATA, MemoryStore, chat, pdf_chunks, rag_messages

question = "햄스터들은 인간과 텔레파시로 대화가 가능한 것은 도넛 행성 탐사선 몇호의 보고에 따른 것인가?"

# (1) RAG 없이: 질문만 보냄
plain = chat([{"role": "user", "content": question + " 한두 문장으로 답해."}])
print("(1) RAG 없이:", plain)

# (2) RAG: 문서를 조각내 임베딩 -> 질문과 가까운 조각 검색 -> 프롬프트에 붙여서 질문
store = MemoryStore(pdf_chunks(DATA / "donut_report.pdf", size=150, overlap=30))
results = store.search(question, k=2)
print("(2) 저장한 조각:", len(store.chunks), "개, 찾은 조각:")
for score, c in results:
    print(f"    {score:.3f} | {c['text'][:40].replace(chr(10), ' ')}...")
answer = chat(rag_messages(question, results))
print("(2) RAG:", answer)
print("(3) 답에 문서의 '7호'가 들어 있나: RAG 없이", "7호" in plain, "/ RAG", "7호" in answer)
