# 13권 · 3 실습 27 해답
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent.parent / "04_files"     # answers 폴더 옆의 04_files
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(BASE / "data" / "data.csv")
d45 = df[df["Duration"] == 45]
d45.to_csv(OUT / "duration45.csv", index=False)

back = pd.read_csv(OUT / "duration45.csv")
print("저장한 행 수:", len(back))
print("열 이름:", list(back.columns))
print(back.head(3))
