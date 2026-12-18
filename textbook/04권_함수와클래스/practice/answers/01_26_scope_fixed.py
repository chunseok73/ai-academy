# 04권 · 1 실습 26 해답: 필요한 값은 return으로 돌려받아 밖에서 씁니다.
rate = 0.1

def discount_amount(price):
    amount = price * rate
    return amount

amount = discount_amount(20000)
print(20000 - amount)
print(rate)
print(amount)
