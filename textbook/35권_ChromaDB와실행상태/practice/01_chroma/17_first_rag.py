# 35권 · 8 실습 17 ChromaDB로 RAG (수업 10/12 t08_first_rag, t09_system_prompt)
from chroma_lib import TOP_K, ask, embed, open_collection

client, col = open_collection()
SYSTEM = ("당신은 20년 경력의 장비기술팀 베테랑으로, 현장 동료의 질문에 한국어로 답합니다.\n"
          "규칙\n1. 아래 [근거] 안에서만 답한다.\n"
          "2. 근거에 없는 내용을 물으면 '매뉴얼에서 확인되지 않습니다.'라고만 답한다.\n"
          "3. 모든 문장 끝에 그 문장의 근거 번호를 (근거1)처럼 붙인다.\n"
          "4. 답변은 3문장 이내로 짧게 한다.")
NOT_FOUND = "매뉴얼에서 확인되지 않습니다."

for question in ["챔버 온도는 몇 도를 넘으면 안 되나요?", "니들 침압 기준은?", "이 설비 가격은 얼마인가요?"]:
    r = col.query(query_embeddings=embed([question]), n_results=TOP_K, include=["documents", "metadatas"])
    found, metas = r["documents"][0], r["metadatas"][0]
    context = "".join(f"[근거{i} | {m['source']} {m['page']}페이지]\n{c}\n\n"
                      for i, (c, m) in enumerate(zip(found, metas), start=1))
    answer = ask([{"role": "system", "content": SYSTEM},
                  {"role": "user", "content": f"[매뉴얼 참조]\n{context}[질문]\n{question}"}])
    print(f"[질문] {question}\n[대답] {answer}")
    if NOT_FOUND not in answer:                   # 근거가 있는 답에만 출처
        for i, m in enumerate(metas, start=1):
            print(f"  - 근거{i} | {m['source']} {m['page']}페이지")
    print()
