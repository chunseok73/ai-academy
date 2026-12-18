# 15권 · 3 실습 44 산점도·막대·원·히스토그램
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams["font.family"] = "Malgun Gothic"   # 한글 글꼴(Windows의 맑은 고딕)
plt.rcParams["axes.unicode_minus"] = False       # 음수 기호가 네모로 보이는 것 막기

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "data.csv")
counts = df["Duration"].value_counts().sort_index()      # 운동 시간별 기록 수
x = np.random.default_rng(0).normal(100, 2, 500)        # 평균 100, 표준편차 2인 값 500개

plt.figure(figsize=(8, 6))
plt.subplot(2, 2, 1)
plt.scatter(df["Duration"], df["Calories"], s=10, alpha=0.5)
plt.title("scatter 산점도")

plt.subplot(2, 2, 2)
plt.bar(counts.index.astype(str), counts.values, color="green")
plt.title("bar 막대")

plt.subplot(2, 2, 3)
plt.pie([30, 20, 40, 10], labels=["tiger", "rabbit", "lion", "mouse"],
        explode=[0.3, 0, 0.1, 0], startangle=90)
plt.title("pie 원")

plt.subplot(2, 2, 4)
plt.hist(x)
plt.title("hist 분포")

plt.tight_layout()            # 칸끼리 글자가 겹치지 않게
print("운동 시간별 기록 수:", counts.to_dict())
print("만든 값 500개의 평균:", round(x.mean(), 2))
plt.show()
