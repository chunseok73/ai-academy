# 14권 · 3 실습 33 잘못된 값 고치기: 운동 시간 450분은 45분을 잘못 적은 것으로 봅니다.
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "dirtydata.csv")
print("Duration 최댓값:", df["Duration"].max())
print(df[df["Duration"] > 120])
print()

# 방법 1: 한 칸만 고치기
fixed = df.copy()
fixed.loc[7, "Duration"] = 45
print("방법 1 뒤 7번 행 Duration:", fixed.loc[7, "Duration"])

# 방법 2: 기준(120분)을 넘는 값은 모두 120으로 맞추기
capped = df.copy()
capped.loc[capped["Duration"] > 120, "Duration"] = 120
print("방법 2 뒤 최댓값:", capped["Duration"].max())

# 방법 3: 기준을 넘는 행을 지우기
dropped = df[df["Duration"] <= 120]
print("방법 3 뒤 shape:", dropped.shape)
