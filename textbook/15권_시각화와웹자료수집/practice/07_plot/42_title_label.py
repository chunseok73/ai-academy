# 15권 · 3 실습 42 제목·축 이름·격자와 한글 글꼴
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "data.csv").head(9)      # 앞 9행만 씁니다
print(df[["Duration", "Calories"]].T)

# (1) 글꼴을 정하지 않고 한글 제목을 붙이면?
plt.figure(figsize=(6, 3))
plt.plot(df["Duration"], df["Calories"])
plt.title("운동 시간과 열량")
plt.show()

# (2) 한글 글꼴을 정한 뒤 다시 그리기
plt.rcParams["font.family"] = "Malgun Gothic"   # 한글 글꼴(Windows의 맑은 고딕)
plt.rcParams["axes.unicode_minus"] = False       # 음수 기호가 네모로 보이는 것 막기
plt.figure(figsize=(6, 3))
plt.plot(df["Duration"], df["Calories"], "o-")
plt.title("운동 시간과 열량", fontdict={"color": "red", "size": 15})
plt.xlabel("운동 시간(분)")
plt.ylabel("열량(kcal)")
plt.grid(color="green", linestyle="--", linewidth=0.5)
plt.show()
