# 14권 · 3 실습 39 빈칸 완성: Pulse(맥박)를 기준으로 요약합니다.
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "data.csv")

pulse_median = None          # 빈칸 1: Pulse의 중앙값
high = df[df["Pulse"] > pulse_median]
r = None                     # 빈칸 2: Pulse와 Maxpulse의 상관계수 (소수 둘째 자리 반올림)

print("Pulse 중앙값:", pulse_median)
print("중앙값보다 높은 행 수:", len(high))
print("Pulse-Maxpulse 상관계수:", r)
