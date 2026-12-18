# 14권 · 3 실습 30 빈 값이 있는 행 지우기: 새 표를 받을지, 원본을 바꿀지
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "dirtydata.csv")

df2 = df.dropna()                          # 빈 값이 있는 행을 뺀 새 표
print("dropna() 결과:", df2.shape, "/ 원본:", df.shape)

df3 = df.dropna(subset=["Date"])           # Date가 빈 행만 빼기
print("dropna(subset=['Date']):", df3.shape)

df.dropna(inplace=True)                    # 원본을 직접 바꾸기 (돌려주는 값은 None)
print("inplace=True 뒤 원본:", df.shape)
print("지워진 행 번호:", sorted(set(range(32)) - set(df.index)))
