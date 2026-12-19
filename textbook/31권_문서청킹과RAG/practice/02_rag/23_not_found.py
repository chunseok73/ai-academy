# 31권 · 7 실습 23 문서에 없는 질문: 점수 기준과 "모르면 모른다고"
from rag_lib import DATA, MemoryStore, chat, pdf_chunks

store = MemoryStore(pdf_chunks(DATA / "sample_manual.pdf", size=300, overlap=50))
THRESHOLD = 0.5         # 이 매뉴얼과 bge-m3로 점수를 찍어 보고 정한 값

RULE = ("아래 [문서]만 근거로 답하세요. 문서에 답이 없으면 '문서에서 찾을 수 없습니다'라고만 답하세요.\n"
        "답 끝에 근거로 쓴 페이지를 (p.번호)로 적으세요.")


def answer(question):
    results = store.search(question, k=3, threshold=THRESHOLD)
    if not results:                                   # 검색에서 걸러지면 LLM을 부르지 않음
        return "문서에서 찾을 수 없습니다. (검색 점수가 기준보다 낮음)"
    context = "\n\n".join(f"[p.{c['metadata']['page']}] {c['text']}" for _, c in results)
    return chat([{"role": "system", "content": RULE},
                 {"role": "user", "content": f"[문서]\n{context}\n\n[질문]\n{question}"}])


for q in ["소켓 삽발 횟수가 몇 회가 되면 교체하나요?",      # 문서에 있음
          "TS-2000의 구입 가격은 얼마인가요?",              # 문서에 없음 (설비 이야기)
          "오늘 서울 날씨 어때?"]:                          # 문서와 관계없음
    top = store.search(q, k=1)[0][0]
    print(f"Q. {q} (가장 높은 점수 {top:.3f})")
    print("A.", answer(q))
