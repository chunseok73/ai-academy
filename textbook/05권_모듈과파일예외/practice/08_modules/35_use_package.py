# 05권 · 1 실습 35 패키지 사용: 폴더(shop) 안의 모듈(discount)을 불러옵니다.
import shop
from shop.discount import apply_rate
import shop.discount as dc

print("shop 버전:", shop.VERSION)
print(apply_rate(20000, 0.25))
print(dc.member_price(31500, True), dc.member_price(31500, False))
