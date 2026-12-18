# 05권 · 1 실습 35 shop 패키지의 discount 모듈
def apply_rate(price, rate):
    return int(price * (1 - rate))


def member_price(price, is_member):
    if is_member:
        return apply_rate(price, 0.1)
    return price
