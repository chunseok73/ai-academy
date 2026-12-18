# 16권 · 4 실습 7 해답
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "01_http"))   # mini_web.py가 있는 폴더
import requests
from mini_web import start

base = start()
for email in ["lee@hanmail.net", "kim@hanmail.net"]:
    r = requests.get(base + "/check_email/", params={"email": email}, timeout=5)
    is_exists = r.json()["is_exists"]
    if is_exists:
        print(email, "→ 이미 사용 중인 이메일!")
    else:
        print(email, "→ 사용 가능한 이메일!")
print("마지막 요청 주소:", r.url.replace(base, ""))
