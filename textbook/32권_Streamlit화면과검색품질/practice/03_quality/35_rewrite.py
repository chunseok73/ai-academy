# 32권 · 7 실습 35 질문 재작성 (수업 10/12 t10_query_rewrite)
from rag_lib import DATA, MemoryStore, chat, pdf_chunks

store = MemoryStore(pdf_chunks(DATA / "sample_manual.pdf", 300, 50))
REWRITE = ("당신은 설비 매뉴얼 검색 도우미입니다.\n"
           "현장 질문을, 설비 매뉴얼에 쓰일 법한 기술 용어를 사용한 한국어 질문 한 문장으로 재작성하세요.\n"
           "설명을 붙이지 말고 재작성된 질문 한 문장만 출력하세요.")


def rank_of(results, target):
    """target 글자가 들어 있는 조각의 순위(1부터), 없으면 None"""
    for i, (_, c) in enumerate(results, start=1):
        if target in c["text"]:
            return i
    return None


def show(title, results):
    print(f"--- {title}")
    for rank, (score, c) in enumerate(results, start=1):
        print(f"{rank}위 (유사도 {score:.4f} | {c['metadata']['page']}페이지) {c['text'].replace(chr(10), ' ')[:34]}...")


for question, target in [("핸들러가 자꾸 걸리는데 왜 그래요?", "핸들러 잼"),
                         ("설비가 너무 뜨거워요", "125도 초과")]:
    print(f"\n[원본 질문] {question}")
    naive = store.search(question, k=3)
    show("Naive 검색 (원본 질문)", naive)
    rewritten = chat([{"role": "system", "content": REWRITE}, {"role": "user", "content": question}])
    print(f"[재작성된 질문] {rewritten}")
    advanced = store.search(rewritten, k=3)
    show("Advanced 검색 (재작성된 질문)", advanced)
    print(f"'{target}'이 들어 있는 조각의 순위: 원본 {rank_of(naive, target) or '3위 안에 없음'}"
          f" / 재작성 {rank_of(advanced, target) or '3위 안에 없음'}")
