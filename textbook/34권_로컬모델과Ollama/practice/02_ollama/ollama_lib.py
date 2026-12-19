# 34권 · (01_local과 같은 파일) 이 PC의 Ollama를 requests로 부르는 도우미 (수업 10/13 rag.py의 _post, OllamaError를 줄인 것)
import requests

BASE = "http://localhost:11434"            # Ollama 서버 주소 (이 PC)
LLM = "qwen2.5:7b-instruct-q4_K_M"         # 수업 기본 모델 (7.6B, 4비트)
SMALL = "llama3.2"                         # 작은 모델 (3.2B, 32권에서 받음)


class OllamaError(RuntimeError):
    """모델 서버가 꺼져 있거나, 모델이 없거나, 너무 오래 걸릴 때 (발표 당일 사고 1순위)"""


def call(method, path, body=None, base=BASE, timeout=300):
    """Ollama에 요청하고 JSON을 돌려줌. 실패하면 traceback 대신 알아보기 쉬운 OllamaError"""
    url = base + path
    try:
        r = requests.request(method, url, json=body, timeout=timeout)
    except requests.exceptions.Timeout:                 # ConnectionError보다 먼저 검사
        raise OllamaError(f"모델 서버가 {timeout}초 안에 답하지 않았습니다: {url}") from None
    except requests.exceptions.ConnectionError:
        raise OllamaError(f"모델 서버에 연결할 수 없습니다: {url}\n"
                          "  Ollama가 실행 중인지 확인하세요 (작업 표시줄 아이콘, 또는 ollama serve).") from None
    if r.status_code == 404 and body and "model" in body:
        raise OllamaError(f"이 PC에 없는 모델입니다: {body['model']}\n"
                          f"  ollama pull {body['model']} 으로 받은 뒤 다시 실행하세요.")
    if r.status_code >= 400:
        raise OllamaError(f"모델 서버 오류 {r.status_code}: {r.text[:120]}")
    return r.json()


def chat(model, question, num_predict=200, base=BASE, timeout=300, **extra):
    """Ollama 고유 API(/api/chat)로 한 번 묻기. 답과 시간 정보가 든 사전을 그대로 돌려줌"""
    body = {"model": model, "messages": [{"role": "user", "content": question}], "stream": False,
            "options": {"temperature": 0, "seed": 42, "num_predict": num_predict}}
    body.update(extra)                                   # keep_alive 같은 값
    return call("POST", "/api/chat", body, base=base, timeout=timeout)


def sec(ns):
    """Ollama의 시간 값은 나노초(10억분의 1초) 단위"""
    return ns / 1_000_000_000


def gb(n):
    """바이트 -> GB (ollama list와 같이 1GB = 10억 바이트)"""
    return n / 1_000_000_000


def unload_all():
    """메모리에 올라간 모델을 모두 내림 (keep_alive 0)"""
    for m in call("GET", "/api/ps")["models"]:
        call("POST", "/api/generate", {"model": m["name"], "keep_alive": 0})
