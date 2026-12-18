# 18권 · 4 실습 32 ORM으로 조회하기 (수업 08/28의 filter·Q·__키워드·order_by)
from django.db.models import Q
from orm_setup import seed
from studyapp.models import Address

seed()                                                    # 수업 09/02의 9명
names = lambda qs: [a.name for a in qs]

print("(1) all:", names(Address.objects.all()))
print("(2) get(id=4):", Address.objects.get(id=4))
print("(3) filter(addr='서울시'):", names(Address.objects.filter(addr='서울시')))
print("(4) filter(name__startswith='이'):", names(Address.objects.filter(name__startswith='이')))
print("(5) filter(name__contains='순'):", names(Address.objects.filter(name__contains='순')))
print("(6) filter(addr__in=[...]):", names(Address.objects.filter(addr__in=['부산시', '광주시'])))
print("(7) filter(id__gte=7):", names(Address.objects.filter(id__gte=7)))
print("(8) exclude(addr='서울시'):", names(Address.objects.exclude(addr='서울시')))
print("(9) Q(...) | Q(...):", names(Address.objects.filter(Q(name='홍길동') | Q(addr='부산시'))))
print("(10) filter(rdate__day=3):", names(Address.objects.filter(rdate__day=3)))
print("(11) order_by('-name', 'id'):", names(Address.objects.all().order_by('-name', 'id')))
print("(12) count / first:", Address.objects.filter(addr='서울시').count(), "/", Address.objects.order_by('rdate').first())
print("(13) values('name', 'addr')[:2]:", list(Address.objects.values('name', 'addr')[:2]))
print("(14) 실제 SQL:", Address.objects.filter(name__startswith='이').order_by('-id').query)
