# 37권 · 8 실습 40 /chat/stream: 답을 조각으로 흘려받기 (SSE)
import json
import time

import requests

from server_lib import start_server

Q = {"question": "소켓 교체할 때 뭘 조심해야 하나요?", "history": [], "user": None}

with start_server("api:app") as s:
    requests.get(s.base + "/health", timeout=300)          # 창고 준비(임베딩)는 미리

    t0 = time.time()
    with requests.post(s.base + "/chat/stream", json=Q, stream=True, timeout=600) as r:
        r.encoding = "utf-8"                                  # SSE는 UTF-8 (charset이 없어도 못 박음)
        print("Content-Type:", r.headers["content-type"])
        raw, events, name = [], [], None
        for line in r.iter_lines(decode_unicode=True):
            if len(raw) < 8:
                raw.append(line)
            if line.startswith("event:"):
                name = line.split(":", 1)[1].strip()
            elif line.startswith("data:"):
                events.append((name, json.loads(line.split(":", 1)[1]), time.time() - t0))
    total = time.time() - t0

    print("\n받은 그대로의 앞 8줄")
    for line in raw:
        print("  |", line)

    print("\n이벤트 순서 (token은 묶어서)")
    tokens = [e for e in events if e[0] == "token"]
    shown = False
    for name, data, t in events:
        if name != "token":
            print(f"  {t:6.1f}초  {name:8} {json.dumps(data, ensure_ascii=False)[:70]}")
        elif not shown:
            print(f"  {t:6.1f}초  token    첫 조각 {data['t']!r} ... 모두 {len(tokens)}번, 마지막 {tokens[-1][2]:.1f}초")
            shown = True
    print("\n[이어 붙인 답]", "".join(d["t"] for _, d, _ in tokens))

    t1 = time.time()
    requests.post(s.base + "/chat", json=Q, timeout=600)
    print(f"\n첫 조각까지 {tokens[0][2]:.1f}초 / 스트림 전체 {total:.1f}초")
    print(f"같은 질문을 /chat으로 한 번 더: {time.time() - t1:.1f}초")
