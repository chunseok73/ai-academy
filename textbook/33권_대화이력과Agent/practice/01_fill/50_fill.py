# 33권 · 7 실습 50 빈칸 완성: LLM에 보낼 지난 대화 고르기
# 빈칸 두 줄을 고쳐, 이번 질문(Q4)은 빼고 그 앞의 최근 TURNS쌍(질문+답)만 role과 content로 꺼내세요.
TURNS = 2
messages = [
    {"role": "user", "content": "Q1"}, {"role": "assistant", "content": "A1", "sources": ["p.1"]},
    {"role": "user", "content": "Q2"}, {"role": "assistant", "content": "A2", "sources": ["p.3"]},
    {"role": "user", "content": "Q3"}, {"role": "assistant", "content": "A3", "sources": ["p.4"]},
    {"role": "user", "content": "Q4"},                                   # 이번 질문 (이미 저장됨)
]
recent = messages[-TURNS:]                                    # 빈칸 1: 마지막(이번 질문)은 빼고 그 앞 TURNS쌍
history = [{"role": m["role"]} for m in recent]               # 빈칸 2: content도 함께 (sources는 화면용이라 뺌)
for m in history:
    print(m)
