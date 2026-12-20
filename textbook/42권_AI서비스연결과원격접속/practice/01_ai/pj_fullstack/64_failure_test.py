# 42권 · 9 실습 64 AI가 실패해도 게시판은 살아 있게 (시간 초과, 모델 꺼짐)
import os

from fastapi.testclient import TestClient

from fs1_boardback.app import main

client = TestClient(main.app)


def try_summary(label, env, idx):
    os.environ.update(env)
    r = client.post(f"/ai/summary/{idx}")
    print(f"{label} -> {r.status_code} {r.json()}")


try_summary("(1) 모델 꺼짐(없는 주소)", {"AI_MODE": "real", "OLLAMA_BASE": "http://127.0.0.1:9", "AI_TIMEOUT": "120"}, 5)
try_summary("(2) 시간 제한 0.01초", {"AI_MODE": "real", "OLLAMA_BASE": "http://localhost:11434", "AI_TIMEOUT": "0.01"}, 6)
r = client.get("/reboards/5")
print("(3) 그동안 게시판 GET /reboards/5 ->", r.status_code, r.json()["subject"])
r = client.get("/health")
print("(4) /health ->", r.status_code, r.json()["ai"])
