# 04권 · 1 실습 26 변수의 범위: 함수 안에서 만든 이름은 함수 밖에서 보이지 않습니다.
rate = 0.1

def discount(price):
    amount = price * rate
    return price - amount

print(discount(20000))
print(rate)
print(amount)
