# 02권 · 1 실습 10 변경 해답: count를 5로 바꾸면 35000원이 되어 무료 배송입니다.
price = 7000
count = 5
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
