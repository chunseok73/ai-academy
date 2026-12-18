# 03권 · 1 실습 17 변경 해답: 매주 15000원, 목표 100000원
balance = 0
week = 0
target = 100000

while balance < target:
    week += 1
    balance += 15000
    print(week, "주차 잔액:", balance)

print(week, "주 만에 목표", target, "원을 넘었습니다.")
