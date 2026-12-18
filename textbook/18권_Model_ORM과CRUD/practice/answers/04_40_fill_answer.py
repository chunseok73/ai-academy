# 18권 · 4 실습 40 해답: 서울시 사람을 최근 날짜부터 보기
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "pj_study"))   # orm_setup.py가 있는 폴더
from orm_setup import seed
from studyapp.models import Address

seed()
rows = Address.objects.filter(addr='서울시')
rows = rows.order_by('-rdate', 'id')
print("개수:", rows.count())
for a in rows:
    print(a.rdate.strftime("%m/%d"), a.name)
