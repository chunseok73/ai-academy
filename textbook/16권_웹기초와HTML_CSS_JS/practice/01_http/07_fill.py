# 16권 · 4 실습 7 빈칸 완성: 회원가입 화면의 "중복확인"을 Python으로 흉내 내기
import requests
from mini_web import start

base = start()
for email in ["lee@hanmail.net", "kim@hanmail.net"]:
    r = requests.get(base + "/check_email/", params=None, timeout=5)   # 빈칸 1: email을 보내는 params
    is_exists = None                                                     # 빈칸 2: 응답 JSON의 is_exists 값
    if is_exists:
        print(email, "→ 이미 사용 중인 이메일!")
    else:
        print(email, "→ 사용 가능한 이메일!")
print("마지막 요청 주소:", r.url.replace(base, ""))
