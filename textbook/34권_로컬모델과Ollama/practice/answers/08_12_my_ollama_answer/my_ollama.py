# 34권 · 8 실습 12 해답: Ollama 호출 함수
import requests


class OllamaError(RuntimeError):
    """모델 서버 연결 실패, 없는 모델 등"""


def ask(question, model="qwen2.5:7b-instruct-q4_K_M", base="http://localhost:11434", timeout=120):
    body = {"model": model, "messages": [{"role": "user", "content": question}],
            "stream": False, "options": {"temperature": 0}}
    try:
        r = requests.post(base + "/api/chat", json=body, timeout=timeout)
    except requests.exceptions.ConnectionError:
        raise OllamaError(f"모델 서버에 연결할 수 없습니다: {base}") from None
    if r.status_code == 404:
        raise OllamaError(f"없는 모델입니다. ollama pull {model} 으로 받으세요.")
    r.raise_for_status()
    data = r.json()
    tokens = data["eval_count"]
    seconds = round(data["eval_duration"] / 1_000_000_000, 2)
    return {"answer": data["message"]["content"].strip(), "tokens": tokens,
            "seconds": seconds, "tok_per_s": round(tokens / seconds, 1)}
