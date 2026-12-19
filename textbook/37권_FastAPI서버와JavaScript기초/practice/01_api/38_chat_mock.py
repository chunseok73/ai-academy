# 37권 · 8 실습 38 응답의 모양 보기 (모델 없이 ENGINE_MODE=mock)
import json

import requests

from server_lib import start_server


def ask(base, question):
    r = requests.post(base + "/chat", json={"question": question, "history": [], "user": None}, timeout=60)
    return r.json()


with start_server("api:app", env={"ENGINE_MODE": "mock"}) as s:
    print("GET /health ->", requests.get(s.base + "/health", timeout=60).json())

    body = ask(s.base, "챔버 온도는 몇 도를 넘으면 안 되나요?")
    print("\nPOST /chat 응답 (JSON)")
    print(json.dumps(body, ensure_ascii=False, indent=2))

    body = ask(s.base, "TS-2000 구조 보여줘")
    print("\n'TS-2000 구조 보여줘' -> drawings:", body["drawings"], "/ equipment_code:", body["equipment_code"])
    for d in body["drawings"]:
        r = requests.get(s.base + d["url"], timeout=30)
        print(f"  GET {d['url']} -> {r.status_code} {r.headers['content-type']} {len(r.content):,}바이트")
    r = requests.get(s.base + "/drawings/sample_manual.pdf", timeout=30)
    print("  GET /drawings/sample_manual.pdf ->", r.status_code, r.json())

    body = ask(s.base, "소켓 교체할 때 뭘 조심해야 하나요?")
    print("\n'소켓 교체할 때 뭘 조심해야 하나요?' -> safety:", body["safety"])
