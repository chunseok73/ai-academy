# 13권 · 3 실습 22 해답
import pandas as pd

df = pd.DataFrame({
    "상품": ["볼펜", "노트", "가위", "풀"],
    "가격": [1500, 3000, 4500, 1200],
    "수량": [4, 5, 1, 10],
})
df["금액"] = df["가격"] * df["수량"]
big = df[df["금액"] >= 10000].sort_values(by="금액", ascending=False)
print(big)
