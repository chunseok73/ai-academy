# 36권 · 8 실습 30 설정을 환경 변수로 (수업 10/13 config.py의 OLLAMA_BASE를 바꿔 끼우기)
import os

import requests


def load_config():
    return {
        "base": os.environ.get("OLLAMA_BASE", "http://localhost:11434"),   # 없으면 기본값
        "model": os.environ.get("LLM_MODEL", "qwen2.5:7b-instruct-q4_K_M"),
        "timeout": int(os.environ.get("OLLAMA_TIMEOUT", "180")),           # 환경 변수는 항상 글자
    }


def check(cfg):
    try:
        v = requests.get(cfg["base"] + "/api/version", timeout=min(cfg["timeout"], 3)).json()["version"]
        return f"연결됨 (Ollama {v})"
    except requests.exceptions.RequestException:
        return "연결할 수 없음 -> 주소, 포트, 서버가 켜져 있는지 확인"


cases = [
    ("아무것도 정하지 않음", {}),
    ("대기 시간만 바꿈", {"OLLAMA_TIMEOUT": "30"}),
    ("다른 서버 주소 (예: WSL의 Ollama)", {"OLLAMA_BASE": "http://127.0.0.1:11999"}),
]
for title, env in cases:
    for k in ("OLLAMA_BASE", "LLM_MODEL", "OLLAMA_TIMEOUT"):
        os.environ.pop(k, None)
    os.environ.update(env)                         # 실습을 위해 이 프로그램 안에서만 바꿈
    cfg = load_config()
    print(f"[{title}] {env}\n  설정: {cfg}\n  결과: {check(cfg)}")
