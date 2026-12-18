# 13권 · 3 실습 27 빈칸 완성: 45분 운동 기록만 골라 새 CSV로 저장합니다.
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)

df = None                                   # 빈칸 1: data/data.csv 읽기
d45 = df[df["Duration"] == 45]
d45.to_csv(OUT / "duration45.csv")          # 빈칸 2: index 열이 저장되지 않게 고치기

back = pd.read_csv(OUT / "duration45.csv")
print("저장한 행 수:", len(back))
print("열 이름:", list(back.columns))
print(back.head(3))
