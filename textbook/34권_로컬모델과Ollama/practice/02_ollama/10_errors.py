# 34권 · 8 실습 10 사고 나기 쉬운 경우를 알아보기 쉬운 안내로 (수업 10/13 OllamaError)
from ollama_lib import LLM, OllamaError, chat

cases = [
    ("Ollama가 꺼져 있음(없는 포트)", dict(model=LLM, base="http://localhost:11999")),
    ("받지 않은 모델 (수업의 gemma3:4b)", dict(model="gemma3:4b")),
    ("모델 이름 오타", dict(model="qwen2.5:7b")),
    ("너무 짧은 대기 시간 0.5초", dict(model=LLM, timeout=0.5, num_predict=300)),
]
for title, kw in cases:
    print(f"[{title}]")
    try:
        r = chat(question="안녕하세요?", **kw)
        print("  답:", r["message"]["content"][:40])
    except OllamaError as e:
        print("  OllamaError:", str(e).replace("\n", "\n  "))
