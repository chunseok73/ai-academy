# 05권 · 1 실습 38 파일에서 가격표 읽기: 코드에 적던 딕셔너리를 파일로 옮깁니다.
from pathlib import Path

BASE = Path(__file__).parent
price_of = {}
with open(BASE / "prices.txt", encoding="utf-8") as f:
    for line in f:
        name, price = line.strip().split(",")
        price_of[name] = int(price)

print(price_of)
cart = [("노트", 4), ("볼펜", 3), ("필통", 1)]
print("상품 금액:", sum(price_of[n] * c for n, c in cart))
