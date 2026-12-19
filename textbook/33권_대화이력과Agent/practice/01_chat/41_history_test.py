# 33권 · 7 실습 41 "넘으면 어떻게 하죠?": 대화 이력이 있을 때와 없을 때
from rag_lib import TS_PDF, MemoryStore, chat, context_of, pdf_chunks

SYSTEM = (
    "당신은 20년 경력의 장비기술팀 베테랑으로, 현장 동료의 질문에 한국어로 답합니다.\n"
    "규칙:\n"
    "1. 아래 [근거] 안에서만 답한다.\n"
    "2. 근거에 없는 내용을 물으면 '매뉴얼에서 확인되지 않습니다.'라고만 답한다.\n"
    "3. 지난 대화를 참고하여 '그건', '그러면' 같은 말이 무엇을 가리키는지 이해한다.\n"
    "4. 답변은 3문장 이내로 짧게 한다."
)

store = MemoryStore(pdf_chunks(TS_PDF))
q1, q2 = "챔버 온도 한계는?", "넘으면 어떻게 하죠?"


def ask(question, history, search_text):
    results = store.search(search_text, k=3)
    messages = ([{"role": "system", "content": SYSTEM}] + history
                + [{"role": "user", "content": f"{context_of(results)}[질문]\n{question}"}])
    pages = ", ".join(f"p.{c['metadata']['page']}" for _, c in results)
    return chat(messages), pages


a1, pages = ask(q1, [], q1)
print(f"[첫 질문] {q1}  (근거 {pages})\n  {a1}\n")
history = [{"role": "user", "content": q1}, {"role": "assistant", "content": a1}]
cases = [("(1) 이력 없이", [], q2),
         ("(2) 이력을 넣음", history, q2),
         ("(3) 이력 + 검색어에 앞 질문도", history, q1 + " " + q2)]
for title, hist, search_text in cases:
    answer, pages = ask(q2, hist, search_text)
    print(f"{title}  검색어: {search_text!r}  (근거 {pages})")
    print(f"  {answer}\n")
