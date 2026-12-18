# 15권 · 3 실습 46 Seaborn으로 상자 그림·회귀선·히트맵
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

plt.rcParams["font.family"] = "Malgun Gothic"   # 한글 글꼴(Windows의 맑은 고딕)
plt.rcParams["axes.unicode_minus"] = False       # 음수 기호가 네모로 보이는 것 막기

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "data.csv")
df["시간대"] = np.where(df["Duration"] >= 60, "60분 이상", "60분 미만")
print(df["시간대"].value_counts())

fig, axes = plt.subplots(1, 2, figsize=(8, 3.2))
sns.boxplot(x="시간대", y="Calories", data=df, ax=axes[0])
sns.regplot(x="Duration", y="Calories", data=df, ax=axes[1], scatter_kws={"s": 10})
plt.tight_layout()
plt.show()

corr = df.corr(numeric_only=True).round(2)     # 글자 열(시간대)은 빼고 계산
print(corr)
plt.figure(figsize=(5, 3.5))
sns.heatmap(corr, annot=True, cmap="viridis")
plt.show()
