# 31권 · 7 실습 26 해답 예: 검색 결과로 RAG 메시지 만들기
RULE = "아래 [문서]만 근거로 답하세요. 문서에 답이 없으면 '문서에서 찾을 수 없습니다'라고만 답하세요."


def build_messages(question, results):
    if not results:
        return None
    ordered = sorted(results, key=lambda t: t[0], reverse=True)
    context = "\n".join(f"[p.{c['metadata']['page']}] {c['text']}" for _, c in ordered)
    return [{"role": "system", "content": RULE},
            {"role": "user", "content": f"[문서]\n{context}\n\n[질문]\n{question}"}]
