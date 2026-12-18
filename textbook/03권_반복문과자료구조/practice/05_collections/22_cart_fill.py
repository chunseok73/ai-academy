# 03권 · 1 실습 22 빈칸 완성: None을 알맞은 코드로 바꾸세요.
# 장바구니의 (상품, 개수)마다 가격표에서 단가를 찾아 합계를 구하고,
# 합계가 30000원 이상이면 배송비 0원, 아니면 3000원입니다.
price_of = {"볼펜": 1500, "노트": 3000, "지우개": 800, "필통": 12000}
cart = [("노트", 4), ("볼펜", 3), ("필통", 1)]

subtotal = 0
for name, count in cart:
    unit = None              # 빈칸 1: 가격표에서 name의 단가
    subtotal += None         # 빈칸 2: 이 상품의 금액
    print(name, count, "개")

if None:                     # 빈칸 3: 무료 배송 조건
    shipping = 0
else:
    shipping = 3000

print("상품 금액:", subtotal, "배송비:", shipping, "결제 금액:", subtotal + shipping)
