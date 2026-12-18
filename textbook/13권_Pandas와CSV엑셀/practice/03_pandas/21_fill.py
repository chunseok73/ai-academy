# 13권 · 3 실습 21 빈칸 완성: 상품 표에서 필요한 것만 꺼냅니다.
import pandas as pd

df = pd.DataFrame({
    "상품": ["볼펜", "노트", "가위", "풀"],
    "가격": [1500, 3000, 4500, 1200],
    "재고": [40, 0, 12, 25],
})

prices = None                     # 빈칸 1: 가격 열(Series)
in_stock = None                   # 빈칸 2: 재고가 0보다 큰 행만
by_price = None                   # 빈칸 3: 가격이 비싼 순서로 정렬

print("가격 열:")
print(prices)
print("재고 있는 상품:")
print(in_stock)
print("비싼 순서:")
print(by_price)
