# 04권 · 1 실습 27 함수로 정리하기: 03권 실습 22의 결제 계산을 함수로 나눕니다.
def calc_subtotal(cart, price_of):
    subtotal = 0
    for name, count in cart:
        subtotal += price_of[name] * count
    return subtotal

def shipping_fee(subtotal, free_from=30000, fee=3000):
    if subtotal >= free_from:
        return 0
    return fee

def checkout(cart, price_of):
    subtotal = calc_subtotal(cart, price_of)
    shipping = shipping_fee(subtotal)
    return subtotal, shipping, subtotal + shipping

price_of = {"볼펜": 1500, "노트": 3000, "지우개": 800, "필통": 12000}
print(checkout([("노트", 4), ("볼펜", 3), ("필통", 1)], price_of))
print(checkout([("필통", 3)], price_of))
s, f, t = checkout([("지우개", 5)], price_of)
print("상품", s, "배송비", f, "결제", t)
