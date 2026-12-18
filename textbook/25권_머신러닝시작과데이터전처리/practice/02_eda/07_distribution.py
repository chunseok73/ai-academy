# 25권 · 6 실습 7 분포와 그룹 비교
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams["font.family"] = "Malgun Gothic"
df = pd.read_csv(Path(__file__).parent.parent / "data" / "movies_dataset.csv")

print("=== 평점 분포 ===")
counts = df["rating"].value_counts().sort_index()
print(counts.to_string())
print("=== 장르별 평균 평점 ===")
print(df.groupby("genre")["rating"].mean().sort_values(ascending=False).round(2).to_string())
print("=== like 비율 ===")
print(f"좋아요(1): {df['like'].sum()}건 ({df['like'].mean() * 100:.1f}%)")
print(f"별로(0) : {(df['like'] == 0).sum()}건 ({(1 - df['like'].mean()) * 100:.1f}%)")
print("=== like별 평점 범위 ===")
print(df.groupby("like")["rating"].agg(["min", "max"]))

counts.plot(kind="bar", figsize=(6, 2.6), color="#4c78a8", rot=0)
plt.title("평점 분포")
plt.xlabel("평점")
plt.ylabel("건수")
plt.show()
