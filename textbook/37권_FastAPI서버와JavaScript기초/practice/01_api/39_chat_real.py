# 37권 · 8 실습 39 진짜 모델(Ollama)로 답하는 API
import time

import requests

from server_lib import start_server

with start_server("api:app") as s:                        # ENGINE_MODE 기본값 real
    t = time.time()
    h = requests.get(s.base + "/health", timeout=300).json()
    print(f"GET /health -> 조각 {h['chunks']}개, 모델 {h['model']} ({time.time() - t:.1f}초)")

    for q in ["챔버 온도는 몇 도를 넘으면 안 되나요?", "이 설비 가격은 얼마인가요?"]:
        t = time.time()
        r = requests.post(s.base + "/chat", json={"question": q, "history": [], "user": None}, timeout=600)
        body = r.json()
        print(f"\n[질문] {q}   -> {r.status_code}, {time.time() - t:.1f}초")
        print("[답]", body["answer"])
        for src in body["sources"]:
            print(f"  근거: {src['source']} {src['page']}페이지 | {src['preview']}")
