# 03권 · 1 실습 19 리스트: 여러 값을 순서대로 저장합니다.
cart = ["볼펜", "노트", "지우개"]
prices = [1500, 3000, 800]

print(cart[0], cart[-1], len(cart))
cart.append("자")
prices.append(1200)
print(cart)
print(cart[1:3])

total = 0
for p in prices:
    total += p
print("합계:", total)

for i in range(len(cart)):
    print(i, cart[i], prices[i])
