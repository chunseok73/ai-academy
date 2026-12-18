# 15권 · 3 실습 47 빈칸 완성: 운동 시간별 기록 수를 막대그래프로
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams["font.family"] = "Malgun Gothic"   # 한글 글꼴(Windows의 맑은 고딕)
plt.rcParams["axes.unicode_minus"] = False       # 음수 기호가 네모로 보이는 것 막기

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "data.csv")
counts = df["Duration"].value_counts().sort_index()

kind = "line"           # 빈칸 1: 막대그래프가 되도록 바꾸기
counts.plot(kind=kind, figsize=(6, 3), color="green")
plt.title("")           # 빈칸 2: 제목 "운동 시간별 기록 수"
plt.xlabel("")          # 빈칸 3: x축 이름 "운동 시간(분)"
plt.ylabel("기록 수")

print("가장 많은 운동 시간:", counts.idxmax(), "분,", counts.max(), "번")
print("그래프 종류:", kind)
plt.show()
