# 20권 · 4 실습 56 ORM으로 집계하기 (GROUP BY, COUNT, MIN, MAX)
from django.db.models import Count, Max, Min
from django.db.models.functions import TruncDate
from orm_setup import seed
from studyapp.models import Address

seed()                                                         # 주소록 9명
qs = Address.objects.values('addr').annotate(cnt=Count('id')).order_by('-cnt', 'addr')
print("(1) 지역별 인원:", list(qs))
print("(2) 실제 SQL:", qs.query)
print("(3) 전체 한 줄 집계:", Address.objects.aggregate(total=Count('id'), first=Min('rdate'), last=Max('rdate')))
qs2 = Address.objects.annotate(d=TruncDate('rdate')).values('d').annotate(cnt=Count('id')).order_by('d')
print("(4) 날짜별 등록:", [(r['d'].isoformat(), r['cnt']) for r in qs2])
print("(5) values 없이 annotate:", [(a.name, a.cnt) for a in Address.objects.annotate(cnt=Count('id'))[:3]])
labels = [r['addr'] for r in qs]
data = [r['cnt'] for r in qs]
print("(6) 차트에 줄 두 리스트:", labels, data)
