# 17권 · 확인용 도우미: runserver를 켜지 않고 Django에 요청을 보내 응답을 봅니다(Django 테스트 Client).
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "pj_study.settings")

import django

django.setup()
from django.test import Client
from django.test.utils import setup_test_environment

setup_test_environment()
client = Client()


def show(path, method="get", data=None, body=True, c=None):
    """요청하고 상태 코드와 (빈 줄을 뺀) 응답 HTML을 출력합니다."""
    r = getattr(c or client, method)(path, data or {})
    print(f"{method.upper()} {path} → {r.status_code}")
    if body:
        text = r.content.decode("utf-8")
        text = re.sub(r"\n\s*\n+", "\n", text).strip()
        print(text)
    return r
