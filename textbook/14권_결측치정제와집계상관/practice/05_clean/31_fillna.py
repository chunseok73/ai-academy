# 14권 · 3 실습 31 빈 값 채우기: 평균, 중앙값, 최빈값 중 무엇으로 채울까
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "dirtydata.csv")
cal = df["Calories"]
print("평균 mean    :", cal.mean())
print("중앙값 median:", cal.median())
print("최빈값 mode  :", cal.mode()[0])
print()

# (1) 수업 코드처럼 열을 꺼내 inplace=True로 채우기
df["Calories"].fillna(200, inplace=True)
print("(1) 열[...].fillna(..., inplace=True) 뒤 빈 값:", df["Calories"].isna().sum())

# (2) 채운 결과를 다시 열에 넣기
x = cal.median()
df["Calories"] = df["Calories"].fillna(x)
print("(2) df['열'] = df['열'].fillna(중앙값) 뒤 빈 값:", df["Calories"].isna().sum())
print(df.loc[[18, 28]])
