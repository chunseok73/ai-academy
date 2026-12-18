# 13권 · 3 실습 21 해답
import pandas as pd

df = pd.DataFrame({
    "상품": ["볼펜", "노트", "가위", "풀"],
    "가격": [1500, 3000, 4500, 1200],
    "재고": [40, 0, 12, 25],
})

prices = df["가격"]
in_stock = df[df["재고"] > 0]
by_price = df.sort_values(by="가격", ascending=False)

print("가격 열:")
print(prices)
print("재고 있는 상품:")
print(in_stock)
print("비싼 순서:")
print(by_price)
