# 16권 · 4 실습 4 GET과 POST: 보낸 값은 어디에 실릴까?
import requests
from mini_web import LAST, start

base = start()
login = {"email": "hong@hanmail.net", "pwd": "1234"}

r1 = requests.get(base + "/echo/", params=login, timeout=5)
print("(1) GET  요청 줄:", LAST["requestline"])
print("         요청 본문:", repr(LAST["body"]))
print("         서버가 읽은 값:", r1.text)

r2 = requests.post(base + "/echo/", data=login, timeout=5)
print("(2) POST 요청 줄:", LAST["requestline"])
print("         Content-Type:", LAST["headers"]["Content-Type"])
print("         요청 본문:", repr(LAST["body"]))
print("         서버가 읽은 값:", r2.text)
