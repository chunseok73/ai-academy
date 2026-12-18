# 13권 · 3 실습 18 DataFrame: 행과 열이 있는 표
import pandas as pd

ds = {
    "칼로리": [400, 300, 350],
    "운동시간": [50, 35, 45],
}
df = pd.DataFrame(ds)
print(df)
print("shape  :", df.shape)
print("columns:", list(df.columns))
print()

print("열 하나 df['칼로리'] → Series")
print(df["칼로리"])
print()
print("행 하나 df.loc[1]")
print(df.loc[1])
print()
print("df.loc[0:1]  (이름표 기준, 1 포함)")
print(df.loc[0:1])
print("df.iloc[0:1] (위치 기준, 1 미포함)")
print(df.iloc[0:1])
print()

df2 = pd.DataFrame(ds, index=["d1", "d2", "d3"])
print(df2)
print(df2.loc["d2", "운동시간"])
