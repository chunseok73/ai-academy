# 37권 · 8 실습 36 첫 FastAPI 서버를 켜고 다른 프로그램(여기서는 requests)으로 부르기
import requests

from server_lib import start_server

with start_server("hello_api:app") as s:
    print("서버 주소:", s.base)
    s.show_log("서버를 켰을 때")

    tests = [
        ("GET", "/hello", None),
        ("GET", "/hello?name=홍길동", None),
        ("POST", "/add", {"a": 3, "b": 4}),
        ("POST", "/add", {"a": "셋", "b": 4}),      # 정수가 아님
        ("GET", "/nothing", None),                  # 없는 주소
    ]
    for method, path, body in tests:
        r = requests.request(method, s.base + path, json=body, timeout=10)
        print(f"\n{method} {path}" + (f"  본문 {body}" if body else ""))
        print("  ->", r.status_code, r.headers["content-type"])
        print("  ->", r.text[:150])

    # FastAPI가 만들어 주는 설명서
    spec = requests.get(s.base + "/openapi.json", timeout=10).json()
    print("\n/openapi.json에 적힌 주소:", list(spec["paths"]))
    r = requests.get(s.base + "/docs", timeout=10)
    print("/docs ->", r.status_code, r.headers["content-type"], "(브라우저로 열면 시험해 볼 수 있는 설명서 화면)")
    print()
    s.show_log("요청을 받을 때마다 서버가 쓴 줄")
