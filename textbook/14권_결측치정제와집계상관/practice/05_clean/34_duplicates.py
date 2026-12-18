# 14권 · 3 실습 34 중복 행 찾기와 지우기
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "dirtydata.csv")

print("duplicated(): 앞에 같은 행이 있으면 True")
dup = df.duplicated()
print("중복 행 수:", dup.sum(), "/ 행 번호:", list(df[dup].index))
print(df.loc[[11, 12]])
print()

df2 = df.drop_duplicates()
print("drop_duplicates() 뒤:", df2.shape, "/ 원본:", df.shape)
print("12번 행이 남아 있나:", 12 in df2.index)
