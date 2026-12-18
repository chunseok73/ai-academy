# 20권 · 연습 도우미: Django 설정을 켜고, 연습 데이터를 늘 같은 상태로 되돌립니다.
#   seed()          주소록을 수업(09/02)의 9명으로
#   seed_members()  회원을 수업(08/28)의 2명(비밀번호 1234, 암호화해서)으로, 세션도 비움
#   reset_uploads() 업로드 행과 media/uploads 폴더를 비움
import os
import shutil
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "pj_study.settings")

import django

django.setup()
from django.conf import settings
from django.db import connection
from studyapp.models import Address

ROWS = [('홍길동', '서울시', 0), ('김유신', '서울시', 0), ('강감찬', '서울시', 1),
        ('이순신', '부산시', 1), ('장영실', '부산시', 2), ('유관순', '광주시', 2),
        ('세종대왕', '대전시', 3), ('신사임당', '인천시', 3), ('안중근', '서울시', 4)]
BASE = datetime(2026, 9, 1, 10, 0)       # 실행할 때마다 같은 결과가 나오도록 날짜를 고정
MEMBERS = [('hong@hanmail.net', '홍길동', '1234', '0101231234'),
           ('lee@hanmail.net', '이순신', '1234', '0101231235')]


def _restart_id(table):
    with connection.cursor() as cur:
        cur.execute("DELETE FROM sqlite_sequence WHERE name = %s", [table])


def reset():
    """주소를 모두 지우고 번호(id)도 1부터 다시 시작하게 합니다."""
    Address.objects.all().delete()
    _restart_id('studyapp_address')


def seed():
    reset()
    Address.objects.bulk_create([Address(name=n, addr=a, rdate=BASE + timedelta(days=d)) for n, a, d in ROWS])


def seed_members():
    from django.contrib.auth.hashers import make_password
    from django.contrib.sessions.models import Session
    from studyapp.models import Member
    Member.objects.all().delete()
    Session.objects.all().delete()
    for e, n, p, ph in MEMBERS:
        Member(email=e, name=n, pwd=make_password(p), phone=ph).save()


def reset_uploads():
    from uploadapp.models import Upload
    Upload.objects.all().delete()
    _restart_id('uploadapp_upload')
    shutil.rmtree(settings.MEDIA_ROOT / 'uploads', ignore_errors=True)
