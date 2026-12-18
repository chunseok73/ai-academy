# 13권 · 3 실습 23 CSV 읽기: 수업의 운동 기록 data.csv(169행)
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent / "data"
df = pd.read_csv(DATA / "data.csv")

print("shape:", df.shape)
print()
print("head(): 앞 5행")
print(df.head())
print()
print("tail(3): 뒤 3행")
print(df.tail(3))
print()
print("info(): 열마다 자료형과 비어 있지 않은 값의 수")
df.info()
print()
print("print(df)로 모두 보이는 최대 행 수:", pd.options.display.max_rows)
