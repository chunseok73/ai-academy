# 14권 · 3 실습 38 상관관계: 두 열이 함께 커지고 작아지는 정도 (-1 ~ 1)
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "data.csv")

c = df.corr().round(2)
print(c)
print()
print("Calories와의 상관계수 (큰 순서)")
print(c["Calories"].drop("Calories").sort_values(ascending=False))
