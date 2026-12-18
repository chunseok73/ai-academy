# 19권 · 4 실습 46 세션: 쿠키에는 번호표만, 내용은 서버에
from study_client import client, login, pick, show     # Django 설정을 먼저 켬
from django.contrib.sessions.models import Session
from django.test import Client

home = lambda c=client: pick(c.get("/studyapp/"), "who")
print("(1) 로그인 전 홈:", home())
login()
cookie = client.cookies["sessionid"]
print("(2) 브라우저가 받은 쿠키:", cookie.key, "/ 값 길이", len(cookie.value), "/ max-age", cookie["max-age"])
print("(3) 서버 세션 저장소:", dict(client.session.items()))
print("(4) django_session 테이블 행 수:", Session.objects.count())
print("(5) 로그인 후 홈:", home())
print("(6) 다른 브라우저(새 Client)의 홈:", home(Client()))
show("/studyapp/logout/", body=False)
print("(7) 로그아웃 후 세션:", dict(client.session.items()), "/ 테이블 행 수:", Session.objects.count())
print("(8) 로그아웃 후 홈:", home())
