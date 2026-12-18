# 18권 · 4 실습 40 빈칸 완성: 서울시 사람을 최근 날짜부터 보기
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "pj_study"))   # orm_setup.py가 있는 폴더
from orm_setup import seed
from studyapp.models import Address

seed()
rows = Address.objects.all()        # 빈칸 1: 주소(addr)가 서울시인 행만
rows = rows.order_by('id')          # 빈칸 2: 날짜(rdate)가 최근인 것부터, 같으면 id 작은 것부터
print("개수:", rows.count())
for a in rows:
    print(a.rdate.strftime("%m/%d"), a.name)
