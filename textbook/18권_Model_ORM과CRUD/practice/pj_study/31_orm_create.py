# 18권 · 4 실습 31 ORM으로 입력하기 (수업 08/25~26의 shell 입력을 파일로)
from datetime import datetime
from orm_setup import reset
from studyapp.models import Address

reset()                                                   # 빈 테이블에서 시작
print("(1) 처음 개수:", Address.objects.count())

address = Address(name='홍길동', addr='서울시', rdate=datetime(2026, 9, 1, 10, 0))
print("(2) save 전 id:", address.id)
address.save()                                            # INSERT
print("    save 후 id:", address.id)

address1 = Address(name='이순신', addr='부산시', rdate=datetime(2026, 9, 2, 10, 0))
address2 = Address(name='유관순', addr='광주시', rdate=datetime(2026, 9, 3, 10, 0))
address3 = Address(name='을지문덕', addr='대전시', rdate=datetime(2026, 9, 3, 10, 0))
Address.objects.bulk_create([address1, address2, address3])   # 여러 개를 한 번에

print("(3) 개수:", Address.objects.count())
for row in Address.objects.all().values():
    print("   ", row)
print("(4) 객체 출력(__str__):", Address.objects.all())
