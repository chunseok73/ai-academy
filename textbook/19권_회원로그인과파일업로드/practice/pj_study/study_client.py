# 19권 · 확인용 도우미: 주소록 9명과 회원 2명으로 되돌린 뒤 Django 테스트 Client로 요청합니다.
import re
import orm_setup
from django.test import Client
from django.test.utils import setup_test_environment

setup_test_environment()
client = Client()
orm_setup.seed()
orm_setup.seed_members()


def show(path, method="get", data=None, body=True, c=None):
    r = getattr(c or client, method)(path, data or {})
    extra = f" (Location: {r.headers['Location']})" if r.status_code in (301, 302) else ""
    print(f"{method.upper()} {path} → {r.status_code}{extra}")
    if body:
        print(re.sub(r"\n\s*\n+", "\n", r.content.decode("utf-8")).strip())
    return r


def pick(r, cls):
    """응답 HTML에서 class="cls"인 p 태그의 글자를 꺼냅니다(없으면 None)."""
    m = re.search(rf'<p class="{cls}">(.*?)</p>', r.content.decode("utf-8"))
    return m.group(1) if m else None


def login(c=None, email="hong@hanmail.net", pwd="1234"):
    return (c or client).post("/studyapp/login/login_ok/", {"email": email, "pwd": pwd})
