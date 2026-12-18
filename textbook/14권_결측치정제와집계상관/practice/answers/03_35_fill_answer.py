# 14권 · 3 실습 35 해답
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "dirtydata.csv")

df = df.drop_duplicates()
df = df.dropna(subset=["Date"])
df["Date"] = pd.to_datetime(df["Date"], format="mixed")
df.loc[df["Duration"] > 120, "Duration"] = 120
df["Calories"] = df["Calories"].fillna(df["Calories"].median())

print("shape:", df.shape)
print("남은 빈 값:", int(df.isna().sum().sum()))
print("Duration 최댓값:", df["Duration"].max())
print("Calories 평균:", round(df["Calories"].mean(), 1))
