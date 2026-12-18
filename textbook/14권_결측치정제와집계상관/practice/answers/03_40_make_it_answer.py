# 14권 · 3 실습 40 해답
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "dirtydata.csv")

df = df.drop_duplicates()
df = df.dropna(subset=["Date"])
df.loc[df["Duration"] > 120, "Duration"] = 120
df["Calories"] = df["Calories"].fillna(df["Calories"].mean())

print("정리 뒤 행 수:", len(df))
print("Duration별 Calories 평균")
print(df.groupby("Duration")["Calories"].mean().round(1))
print("Duration-Calories 상관계수:", round(df["Duration"].corr(df["Calories"]), 2))
