# 03권 · 1 실습 17 while: 목표 금액이 될 때까지 반복합니다.
balance = 0
week = 0
target = 50000

while balance < target:
    week += 1
    balance += 12000
    print(week, "주차 잔액:", balance)

print(week, "주 만에 목표", target, "원을 넘었습니다.")
