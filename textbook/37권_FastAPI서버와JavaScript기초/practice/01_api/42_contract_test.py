# 37권 · 8 실습 42 연동 시험: "누구 잘못인가"를 사람이 따지지 않게 (수업 10/13 _연동시험.py를 줄인 것)
import json
import sys

import requests

from server_lib import start_server

Q = {"question": "TS-2000 구조 보여줘", "history": [], "user": None}


def contract_test(base):
    ok, ng = 0, []

    def check(name, cond):
        nonlocal ok
        if cond:
            ok += 1
        else:
            ng.append(name)

    r = requests.get(base + "/health", timeout=300)
    check("health 200, ok true", r.status_code == 200 and r.json().get("ok") is True)

    r = requests.post(base + "/chat", json=Q, timeout=600)
    body = r.json() if r.status_code == 200 else {}
    check("chat 200", r.status_code == 200)
    check("응답 키 다섯 개", all(k in body for k in ("answer", "log_id", "sources", "drawings", "safety")))
    check("sources는 객체 목록", all(isinstance(x, dict) for x in body.get("sources", [])))
    check("drawings는 url", bool(body.get("drawings")) and all("url" in d for d in body["drawings"]))
    for d in body.get("drawings", [])[:1]:
        if "url" in d:
            rd = requests.get(base + d["url"], timeout=30)
            check("도면 이미지 200", rd.status_code == 200 and rd.headers["content-type"].startswith("image/"))
    check("등록 안 된 파일은 404", requests.get(base + "/drawings/sample_manual.pdf", timeout=30).status_code == 404)

    bad = [{"quetsion": "오타"}, {"question": "  "}, {"question": "x", "history": [{"role": "system", "content": "a"}]}]
    check("규격 위반 요청 3개는 422",
          all(requests.post(base + "/chat", json=b, timeout=60).status_code == 422 for b in bad))
    check("feedback 미지원은 501",
          requests.post(base + "/feedback", json={"log_id": 1, "value": "good"}, timeout=30).status_code == 501)

    names, text = [], ""
    with requests.post(base + "/chat/stream", json=Q, stream=True, timeout=600) as sr:
        sr.encoding = "utf-8"
        check("stream은 text/event-stream", "text/event-stream" in sr.headers.get("content-type", ""))
        name = None
        for line in sr.iter_lines(decode_unicode=True):
            if line.startswith("event:"):
                name = line.split(":", 1)[1].strip()
            elif line.startswith("data:") and name:
                names.append(name)
                if name == "token":
                    text += json.loads(line.split(":", 1)[1]).get("t", "")
    check("token이 여러 번", names.count("token") >= 2)
    check("sources가 첫 token보다 먼저", "sources" in names and "token" in names
          and names.index("sources") < names.index("token"))
    check("한글이 깨지지 않음", any("가" <= c <= "힣" for c in text))
    check("마지막은 done", bool(names) and names[-1] == "done")
    return ok, ng


targets = [("api.py (ENGINE_MODE=mock)", "api:app"), ("broken_api.py", "broken_api:app")]
for title, app in targets:
    with start_server(app, env={"ENGINE_MODE": "mock"}) as s:
        ok, ng = contract_test(s.base)
    print(f"[{title}] 통과 {ok} / 실패 {len(ng)}")
    for name in ng:
        print("   실패:", name)
