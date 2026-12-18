# 14권 · 3 실습 39 해답
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "data.csv")

pulse_median = df["Pulse"].median()
high = df[df["Pulse"] > pulse_median]
r = round(df["Pulse"].corr(df["Maxpulse"]), 2)

print("Pulse 중앙값:", pulse_median)
print("중앙값보다 높은 행 수:", len(high))
print("Pulse-Maxpulse 상관계수:", r)
