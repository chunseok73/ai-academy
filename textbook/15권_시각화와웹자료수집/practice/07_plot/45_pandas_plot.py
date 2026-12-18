# 15권 · 3 실습 45 DataFrame으로 바로 그리고 파일로 저장하기
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams["font.family"] = "Malgun Gothic"   # 한글 글꼴(Windows의 맑은 고딕)
plt.rcParams["axes.unicode_minus"] = False       # 음수 기호가 네모로 보이는 것 막기

DATA = Path(__file__).parent.parent / "data"
OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(DATA / "data.csv")

df.plot(kind="scatter", x="Duration", y="Calories", figsize=(6, 3), title="Duration과 Calories")
plt.show()

df["Duration"].plot(kind="hist", bins=10, figsize=(6, 3), title="Duration 분포")
plt.savefig(OUT / "duration_hist.png", dpi=80)          # show보다 먼저 저장
print("저장:", (OUT / "duration_hist.png").name, (OUT / "duration_hist.png").exists())
plt.show()
