# 14권 · 3 실습 32 날짜 형식 맞추기: 글자로 된 날짜를 날짜 자료형으로
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "dirtydata.csv")
print("바꾸기 전 Date 자료형:", df["Date"].dtype)
print(df.loc[[25, 26, 27], ["Date"]])
print()

df = df.dropna(subset=["Date"])                              # 날짜가 없는 22번 행은 지웁니다
df["Date"] = pd.to_datetime(df["Date"], format="mixed")      # 여러 형식을 섞어서 읽기
print("바꾼 뒤 Date 자료형:", df["Date"].dtype)
print(df.loc[[25, 26, 27], ["Date"]])
print()
print("가장 이른 날, 늦은 날:", df["Date"].min().date(), df["Date"].max().date())
