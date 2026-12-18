# 14권 · 3 실습 29 빈 값 찾기: 수업 자료 dirtydata.csv(32행)
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "dirtydata.csv")
print("shape:", df.shape)
print()
print("열마다 빈 값(NaN) 개수")
print(df.isna().sum())
print()
print("빈 값이 하나라도 있는 행")
print(df[df.isna().any(axis=1)])
