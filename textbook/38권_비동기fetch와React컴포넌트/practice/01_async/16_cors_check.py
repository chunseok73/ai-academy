# 38권 · 9 실습 16 CORS: 서버가 "이 출처의 페이지는 읽어도 된다"고 답하는지 보기
# 브라우저가 보내는 것과 같은 Origin 헤더를 붙여 요청하고, 응답 헤더를 본다
import requests

from server_lib import start_server

PAGE = "http://localhost:5173"          # React 개발 서버(npm run dev)의 주소

for title, env in [("CORS 설정 없음", {}), ("API_CORS=1", {"API_CORS": "1"})]:
    with start_server(env=env) as base:
        print(f"[{title}]")
        r = requests.get(base + "/todos/1", headers={"Origin": PAGE}, timeout=10)
        print(f"  GET /todos/1        -> {r.status_code}, Access-Control-Allow-Origin: "
              f"{r.headers.get('access-control-allow-origin')}")
        r = requests.options(base + "/posts", timeout=10, headers={
            "Origin": PAGE, "Access-Control-Request-Method": "POST",
            "Access-Control-Request-Headers": "content-type"})
        print(f"  OPTIONS /posts(사전 확인) -> {r.status_code}, 허락한 방법: {r.headers.get('access-control-allow-methods')}")
        r = requests.get(base + "/todos/1", headers={"Origin": "http://other-site.example"}, timeout=10)
        print(f"  등록 안 된 출처의 GET -> {r.status_code}, Access-Control-Allow-Origin: "
              f"{r.headers.get('access-control-allow-origin')}")
