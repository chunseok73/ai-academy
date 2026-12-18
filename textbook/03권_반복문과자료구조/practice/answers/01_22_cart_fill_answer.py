# 03권 · 1 실습 22 해답
price_of = {"볼펜": 1500, "노트": 3000, "지우개": 800, "필통": 12000}
cart = [("노트", 4), ("볼펜", 3), ("필통", 1)]

subtotal = 0
for name, count in cart:
    unit = price_of[name]
    subtotal += unit * count
    print(name, count, "개", unit * count, "원")

if subtotal >= 30000:
    shipping = 0
else:
    shipping = 3000

print("상품 금액:", subtotal, "배송비:", shipping, "결제 금액:", subtotal + shipping)
