# 04권 · 1 실습 25 매개변수: 기본값과 이름을 붙인 전달
def shipping_fee(subtotal, free_from=30000, fee=3000):
    if subtotal >= free_from:
        return 0
    return fee

print(shipping_fee(28000))
print(shipping_fee(35000))
print(shipping_fee(28000, 20000))
print(shipping_fee(28000, fee=2500))
print(shipping_fee(fee=0, subtotal=1000))
