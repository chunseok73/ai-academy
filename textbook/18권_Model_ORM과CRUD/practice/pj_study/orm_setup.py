# 18권 · ORM 연습 도우미: Django 설정을 켜고, 주소록을 수업(09/02)의 9명으로 되돌리는 seed()를 줍니다.
import os
import sys
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "pj_study.settings")

import django

django.setup()
from django.db import connection
from studyapp.models import Address

ROWS = [('홍길동', '서울시', 0), ('김유신', '서울시', 0), ('강감찬', '서울시', 1),
        ('이순신', '부산시', 1), ('장영실', '부산시', 2), ('유관순', '광주시', 2),
        ('세종대왕', '대전시', 3), ('신사임당', '인천시', 3), ('안중근', '서울시', 4)]
BASE = datetime(2026, 9, 1, 10, 0)       # 실행할 때마다 같은 결과가 나오도록 날짜를 고정


def reset():
    """주소를 모두 지우고 번호(id)도 1부터 다시 시작하게 합니다."""
    Address.objects.all().delete()
    with connection.cursor() as cur:
        cur.execute("DELETE FROM sqlite_sequence WHERE name = 'studyapp_address'")


def seed():
    reset()
    Address.objects.bulk_create([Address(name=n, addr=a, rdate=BASE + timedelta(days=d)) for n, a, d in ROWS])
