# 14권 · 3 실습 35 빈칸 완성: dirtydata.csv를 한 번에 정리합니다.
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "dirtydata.csv")

df = df                                                  # 빈칸 1: 중복 행 지우기
df = df.dropna(subset=["Date"])
df["Date"] = pd.to_datetime(df["Date"], format="mixed")
df.loc[df["Duration"] > 120, "Duration"] = 120
df["Calories"] = df["Calories"]                          # 빈칸 2: 빈 값을 중앙값으로 채우기

print("shape:", df.shape)
print("남은 빈 값:", int(df.isna().sum().sum()))
print("Duration 최댓값:", df["Duration"].max())
print("Calories 평균:", round(df["Calories"].mean(), 1))
