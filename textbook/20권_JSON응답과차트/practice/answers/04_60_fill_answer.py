# 20권 · 4 실습 60 해답: 지역별 인원을 차트용 두 리스트로
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "pj_study"))   # orm_setup.py가 있는 폴더
from orm_setup import seed
from django.db.models import Count
from studyapp.models import Address

seed()
rows = Address.objects.values('addr').annotate(cnt=Count('id'))
rows = rows.order_by('-cnt', 'addr')
labels = [r['addr'] for r in rows]
data = [r.get('cnt') for r in rows]
print("labels:", labels)
print("data:", data)
