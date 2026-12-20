# 42권 · 9 실습 62 서버가 "받을 준비"가 됐는지 확인하기 (/health)
# 서버를 켜지 않고 TestClient로 앱을 바로 부름 (40권 9 실습 44와 같은 방법). AI 설정을 바꿔 가며 세 번.
import importlib
import os

from fastapi.testclient import TestClient

from fs1_boardback.app import main

client = TestClient(main.app)
for label, env in [("(1) mock 모드", {"AI_MODE": "mock"}),
                   ("(2) real 모드, Ollama 켜짐", {"AI_MODE": "real", "OLLAMA_BASE": "http://localhost:11434"}),
                   ("(3) real 모드, 없는 주소", {"AI_MODE": "real", "OLLAMA_BASE": "http://127.0.0.1:9"})]:
    os.environ.update(env)  # ai_engine.settings()가 부를 때마다 읽으므로 바로 반영
    r = client.get("/health")
    print(label, "->", r.status_code, r.json())

print("등록된 주소:", sorted(p for p in main.app.openapi()["paths"]))
