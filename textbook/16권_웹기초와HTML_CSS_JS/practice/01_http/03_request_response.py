# 16권 · 4 실습 3 요청과 응답 들여다보기
import requests
from mini_web import LAST, start

base = start()                                   # 연습 서버 켜기 (주소는 http://127.0.0.1:임의 포트)
r = requests.get(base + "/?page=1", headers={"User-Agent": "study-client"}, timeout=5)

print("[서버가 받은 요청]")
print("요청 줄:", LAST["requestline"])
print("  Host:", LAST["headers"]["Host"].split(":")[0] + ":포트")
for k in ["User-Agent", "Accept"]:
    print(f"  {k}:", LAST["headers"][k])

print("[클라이언트가 받은 응답]")
print("상태:", r.status_code, r.reason)
print("Content-Type:", r.headers["Content-Type"])
print("Content-Length:", r.headers["Content-Length"])
print("본문:", r.text)
