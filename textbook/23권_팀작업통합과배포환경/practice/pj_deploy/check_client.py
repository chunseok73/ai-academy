# 23권 · 5 실습 27 DEBUG와 ALLOWED_HOSTS에 따라 응답이 어떻게 다른지 보기 (서버를 켜지 않고 테스트 Client로)
# 사용법: pj_deploy 폴더에서  py check_client.py         (개발 설정)
#                           py check_client.py deploy  (배포 설정, 연습용 비밀 키를 넣어 실행)
import logging
import os
import re
import sys

if len(sys.argv) > 1 and sys.argv[1] == "deploy":
    os.environ["DEPLOY"] = "True"
    os.environ["DJANGO_SECRET_KEY"] = "practice-only-secret-key-not-for-real-use-0123456789"
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
import django

django.setup()
logging.disable(logging.CRITICAL)        # 서버 로그 대신 결과만 보기
from django.conf import settings
from django.test import Client

client = Client(raise_request_exception=False)
host = settings.ALLOWED_HOSTS[0]


def summary(body):
    text = body.decode("utf-8", "replace")
    if "Traceback" in text or "Exception Value" in text or "Using the URLconf" in text:
        return "자세한 오류 화면(코드 위치·설정 목록이 보임)"
    plain = re.sub(r"<[^>]+>", " ", text.split("<body>")[-1])
    return " ".join(plain.split())[:60]


print(f"[{'배포' if settings.DEPLOY else '개발'}] DEBUG={settings.DEBUG}, ALLOWED_HOSTS={settings.ALLOWED_HOSTS}")
for path, h in [("/", host), ("/nope/", host), ("/boom/", host), ("/", "evil.example.com")]:
    r = client.get(path, HTTP_HOST=h)
    print(f"{path:8} Host={h:25} {r.status_code}  {summary(r.content)}")
