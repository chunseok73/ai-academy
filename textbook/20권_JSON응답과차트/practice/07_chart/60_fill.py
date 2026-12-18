# 20권 · 4 실습 60 빈칸 완성: 지역별 인원을 차트용 두 리스트로
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "pj_study"))   # orm_setup.py가 있는 폴더
from orm_setup import seed
from django.db.models import Count
from studyapp.models import Address

seed()
rows = Address.objects.values('addr')       # 빈칸 1: 지역마다 인원을 cnt라는 이름으로 세기
rows = rows.order_by('addr')                # 빈칸 2: 인원이 많은 지역부터, 같으면 지역 이름 순
labels = [r['addr'] for r in rows]
data = [r.get('cnt') for r in rows]
print("labels:", labels)
print("data:", data)
