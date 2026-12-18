# 05권 · 1 실습 34 모듈 사용: 같은 폴더의 shop_utils.py를 불러옵니다.
import shop_utils
from shop_utils import calc_subtotal, PRICE_OF

cart = [("노트", 4), ("볼펜", 3), ("필통", 1)]
subtotal = calc_subtotal(cart)
print("상품 금액:", subtotal)
print("배송비:", shop_utils.shipping_fee(subtotal))
print("노트 가격:", PRICE_OF["노트"])
print("모듈 이름:", shop_utils.__name__, "/ 이 파일 이름:", __name__)
