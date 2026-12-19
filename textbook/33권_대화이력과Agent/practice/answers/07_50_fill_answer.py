# 33권 · 7 실습 50 해답
TURNS = 2
messages = [
    {"role": "user", "content": "Q1"}, {"role": "assistant", "content": "A1", "sources": ["p.1"]},
    {"role": "user", "content": "Q2"}, {"role": "assistant", "content": "A2", "sources": ["p.3"]},
    {"role": "user", "content": "Q3"}, {"role": "assistant", "content": "A3", "sources": ["p.4"]},
    {"role": "user", "content": "Q4"},                                   # 이번 질문 (이미 저장됨)
]
recent = messages[-(TURNS * 2 + 1):-1]                        # 빈칸 1
history = [{"role": m["role"], "content": m["content"]} for m in recent]   # 빈칸 2
for m in history:
    print(m)
