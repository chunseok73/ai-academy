# 32권 · 7 실습 34 답변 규칙: 근거 번호, 모르면 모른다고, 안전 안내, 출처 (수업 10/12 t09_system_prompt)
from rag_lib import DATA, MemoryStore, chat, pdf_chunks

DOC_NAME = "sample_manual.pdf"
NOT_FOUND = "매뉴얼에서 확인되지 않습니다."
SAFETY_WORDS = ["안전", "소켓 교체", "TIB", "끼임", "LOTO", "보호구", "인터록", "감전", "전원",
                "잠금", "비상정지", "ESD", "정전기", "고온", "화상"]
SYSTEM = (
    "당신은 20년 경력의 장비기술팀 베테랑으로, 현장 동료의 질문에 한국어로 답합니다.\n"
    "규칙\n"
    "1. 아래 [근거] 안에서만 답한다. 근거 밖의 지식은 쓰지 않는다.\n"
    f"2. 근거에 없는 내용을 물으면 '{NOT_FOUND}'라고만 답한다.\n"
    "3. 모든 문장 끝에 그 문장의 근거 번호를 (근거1)처럼 붙인다.\n"
    "4. 답변은 3문장 이내로 짧게 한다."
)

store = MemoryStore(pdf_chunks(DATA / DOC_NAME, 300, 50))
for question in ["소켓 교체할 때 뭘 조심해야 하나요?", "이 설비 가격은 얼마인가요?"]:
    found = store.search(question, k=3)
    context = "".join(f"[근거{i} | {c['metadata']['page']}페이지]\n{c['text']}\n\n"
                      for i, (_, c) in enumerate(found, start=1))
    answer = chat([{"role": "system", "content": SYSTEM},
                   {"role": "user", "content": f"[매뉴얼 참조]\n{context}[질문]\n{question}"}])
    print(f"[질문] {question}")
    print(f"[대답] {answer}")
    hit = [w for w in SAFETY_WORDS if w in question or w in answer]
    if hit:                                    # 안전 관련이면 LLM 답과 상관없이 고정 안내
        print(f"[안전] 작업 전 전원 차단·잠금(LOTO)과 보호구 착용을 확인하세요. (감지: {', '.join(hit)})")
    if NOT_FOUND not in answer:                # 모른다고 답했으면 출처는 보이지 않음
        for i, (_, c) in enumerate(found, start=1):
            print(f"[출처] 근거{i} | {DOC_NAME} {c['metadata']['page']}페이지 | {c['text'].replace(chr(10), ' ')[:28]}...")
    print("-" * 60)
