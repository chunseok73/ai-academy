# 36권 · 8 실습 33 서비스 상태 한눈에 보기 (수업 10/14 FastAPI의 /health 생각)
import socket
import time

import requests

SERVICES = [
    ("Ollama", "http", "http://localhost:11434/api/version"),
    ("MariaDB", "port", ("localhost", 3306)),
    ("FastAPI", "http", "http://localhost:8000/health"),
    ("Streamlit", "port", ("localhost", 8501)),
]
for name, kind, target in SERVICES:
    t = time.perf_counter()
    try:
        if kind == "http":
            code = requests.get(target, timeout=2).status_code
            state = "OK" if code == 200 else f"응답 {code}"
        else:
            with socket.create_connection(target, timeout=2):   # 포트에 연결만 해 봄 (로그인 안 함)
                state = "OK (포트 열림)"
    except (requests.exceptions.RequestException, OSError):
        state = "FAIL (꺼져 있거나 주소·포트가 다름)"
    print(f"{name:10} {str(target):38} {state:28} {(time.perf_counter() - t) * 1000:5.0f}ms")
