# 18권 · 4 실습 33 ORM으로 수정·삭제하기
from orm_setup import seed
from studyapp.models import Address

seed()
a = Address.objects.get(id=2)                 # 하나 꺼내서
a.addr = '경주시'                              # 값을 바꾸고
a.save()                                      # 저장하면 UPDATE
print("(1) get → 바꾸기 → save:", Address.objects.get(id=2))

n = Address.objects.filter(addr='부산시').update(addr='부산광역시')   # 여러 행을 한 번에 UPDATE
print("(2) filter().update() 바뀐 행 수:", n, [str(x) for x in Address.objects.filter(addr='부산광역시')])

print("(3) 하나 삭제:", Address.objects.get(id=9).delete())
print("(4) 여러 개 삭제:", Address.objects.filter(addr='서울시').delete())
print("    남은 개수:", Address.objects.count())

try:
    Address.objects.get(id=9)
except Address.DoesNotExist as e:
    print("(5) 없는 id로 get:", type(e).__name__, "-", e)
print("(6) filter는 없어도 오류 없음:", Address.objects.filter(id=9).exists(), Address.objects.filter(id=9).first())
try:
    Address.objects.get(addr='부산광역시')
except Address.MultipleObjectsReturned as e:
    print("(7) 여러 개를 get:", type(e).__name__)
seed()                                        # 다음 실습을 위해 9명으로 되돌림
