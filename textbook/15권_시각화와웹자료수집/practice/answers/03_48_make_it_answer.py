# 15권 · 3 실습 48 해답
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams["font.family"] = "Malgun Gothic"   # 한글 글꼴(Windows의 맑은 고딕)
plt.rcParams["axes.unicode_minus"] = False       # 음수 기호가 네모로 보이는 것 막기

DATA = Path(__file__).parent.parent / "data"
OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(DATA / "data.csv")

plt.figure(figsize=(8, 3.2))
plt.subplot(1, 2, 1)
plt.scatter(df["Duration"], df["Calories"], s=10)
plt.title("시간과 열량")
plt.subplot(1, 2, 2)
plt.hist(df["Pulse"], bins=10)
plt.title("맥박 분포")
plt.suptitle("운동 기록 요약")
plt.tight_layout()

plt.savefig(OUT / "my_chart.png", dpi=80)
print("저장:", (OUT / "my_chart.png").name, (OUT / "my_chart.png").exists())
print("Duration-Calories 상관계수:", round(df["Duration"].corr(df["Calories"]), 2))
plt.show()
