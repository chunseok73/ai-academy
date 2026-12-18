# 14권 · 3 실습 36 대표값: 평균, 중앙값, 최빈값은 언제 다를까
from pathlib import Path
import pandas as pd

s = pd.Series([1, 3, 2, 5, 1])                 # 수업(08/20)의 예
print("값:", list(s))
print("mean  :", s.mean())
print("median:", s.median())
print("mode  :", list(s.mode()))
print()

s2 = pd.Series([1, 3, 2, 5, 1, 100])           # 아주 큰 값 하나를 추가
print("값:", list(s2))
print("mean  :", round(s2.mean(), 2))
print("median:", s2.median())
print()

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "data.csv")
print("data.csv 요약 describe()")
print(df.describe().round(1))
