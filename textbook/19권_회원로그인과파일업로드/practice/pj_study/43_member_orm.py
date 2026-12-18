# 19권 · 4 실습 43 회원 저장과 비밀번호 암호화
from django.contrib.auth.hashers import check_password, make_password
import orm_setup
from studyapp.models import Member

Member.objects.all().delete()
m = Member(email='hong@hanmail.net', name='홍길동', pwd='1234', phone='0101231234')   # 수업(08/28)처럼
m.save()
print("(1) 저장:", Member.objects.get(pk='hong@hanmail.net'), "/ pwd 칸:", m.pwd)
print("(2) rdate·udate가 자동으로 채워짐:", m.rdate is not None, m.udate is not None)

old_r, old_u = m.rdate, m.udate
m.phone = '0109998888'
m.save()
print("(3) 다시 save → udate만 바뀜:", m.udate > old_u, "/ rdate 그대로:", Member.objects.get(pk=m.pk).rdate == old_r)

try:
    Member(email='hong@hanmail.net', name='가짜', pwd='0000', phone='').save()   # 같은 기본 키로 새 객체를 save
except Exception as e:
    print("(4) 같은 이메일로 새로 save:", type(e).__name__, "-", e)
print("    회원:", Member.objects.count(), "명,", Member.objects.get(pk='hong@hanmail.net'))

h1 = make_password('1234')
h2 = make_password('1234')
print("(5) make_password('1234'):", "$".join(h1.split("$")[:2]) + "$...", "/ 길이", len(h1))
print("(6) 같은 1234인데 결과가 다름:", h1 != h2)
print("(7) check_password:", check_password('1234', h1), check_password('1235', h1), check_password('1234', h2))

orm_setup.seed_members()                      # 수업의 두 회원(비밀번호는 암호화)으로 되돌림
for x in Member.objects.order_by('email'):
    print("   ", x, x.pwd[:20] + "...")
