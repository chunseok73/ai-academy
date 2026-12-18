# 05권 · 1 실습 34 내가 만든 모듈: 04권 실습 27의 함수를 이 파일로 옮겼습니다.
PRICE_OF = {"볼펜": 1500, "노트": 3000, "지우개": 800, "필통": 12000}


def calc_subtotal(cart, price_of=PRICE_OF):
    subtotal = 0
    for name, count in cart:
        subtotal += price_of[name] * count
    return subtotal


def shipping_fee(subtotal, free_from=30000, fee=3000):
    if subtotal >= free_from:
        return 0
    return fee


if __name__ == "__main__":
    print("shop_utils를 직접 실행했을 때만 보이는 시험:", shipping_fee(28000), shipping_fee(30000))
