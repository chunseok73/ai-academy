# 32권 · 7 실습 38 해답: 질문 재작성 메시지와 순위 함수
def rewrite_messages(question):
    system = ("당신은 설비 매뉴얼 검색 도우미입니다.\n"
              "현장 질문을, 설비 매뉴얼에 쓰일 법한 기술 용어를 사용한 한국어 질문 한 문장으로 재작성하세요.\n"
              "설명을 붙이지 말고 재작성된 질문 한 문장만 출력하세요.")
    return [{"role": "system", "content": system}, {"role": "user", "content": question}]


def rank_of(results, target):
    for i, (_, chunk) in enumerate(results, start=1):
        if target in chunk["text"]:
            return i
    return None
