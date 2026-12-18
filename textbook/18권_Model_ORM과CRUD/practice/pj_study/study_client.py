# 18권 · 확인용 도우미: 주소록을 9명으로 되돌린 뒤 Django 테스트 Client로 요청합니다.
import re
import orm_setup
from django.test import Client
from django.test.utils import setup_test_environment

setup_test_environment()
client = Client()
orm_setup.seed()


def show(path, method="get", data=None, body=True, c=None):
    r = getattr(c or client, method)(path, data or {})
    extra = f" (Location: {r.headers['Location']})" if r.status_code in (301, 302) else ""
    print(f"{method.upper()} {path} → {r.status_code}{extra}")
    if body:
        print(re.sub(r"\n\s*\n+", "\n", r.content.decode("utf-8")).strip())
    return r


def names():
    from studyapp.models import Address
    return [f"{a.id}:{a.name}({a.addr})" for a in Address.objects.order_by('id')]
