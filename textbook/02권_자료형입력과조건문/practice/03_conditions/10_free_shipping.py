# 02권 · 1 실습 10 if else: 상품 금액이 30000원 이상이면 배송비가 0원입니다.
price = 7000
count = 4
subtotal = price * count

if subtotal >= 30000:
    shipping = 0
    print("무료 배송 조건을 만족했습니다.")
else:
    shipping = 3000
    print("배송비가 추가됩니다.")

print("상품 금액:", subtotal)
print("배송비:", shipping)
print("결제 금액:", subtotal + shipping)
