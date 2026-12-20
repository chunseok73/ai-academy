# 40권 · 9 실습 49 진짜 서버로 켜고 다른 프로그램처럼 부르기 (수업: uvicorn fs1_boardback.app.main:app)
import requests

from server_lib import start_server

with start_server() as base:
    print("서버:", base)
    r = requests.get(base + "/openapi.json")
    spec = r.json()
    print("(1) 문서 제목:", spec["info"]["title"], "/ 경로:", list(spec["paths"]))

    r = requests.get(base + "/reboards/search", params={"name": "이순신"})
    print("(2) 실제로 보낸 주소:", r.url)
    print("    결과:", [(x["idx"], x["subject"]) for x in r.json()])

    r = requests.post(base + "/reboards", json={"name": "윤동주", "subject": "서버로 쓴 글", "content": "requests"})
    idx = r.json()["idx"]
    print("(3) POST", r.status_code, "idx", idx, "/ Content-Type:", r.headers["content-type"])

    # 브라우저의 React 페이지(http://localhost:5173)가 부를 때 먼저 보내는 사전 확인(preflight)
    r = requests.options(base + "/reboards", headers={"Origin": "http://localhost:5173",
                                                       "Access-Control-Request-Method": "POST",
                                                       "Access-Control-Request-Headers": "content-type"})
    print("(4) OPTIONS", r.status_code)
    for h in ["access-control-allow-origin", "access-control-allow-methods", "access-control-allow-credentials"]:
        print("   ", h, "=", r.headers.get(h))

    r = requests.delete(f"{base}/reboards/{idx}")
    print("(5) DELETE", r.status_code, r.json())
    print("(6) /docs 화면 HTML:", requests.get(base + "/docs").status_code, "(화면의 JS, CSS는 인터넷 CDN에서 받음)")
print("서버를 껐습니다")
