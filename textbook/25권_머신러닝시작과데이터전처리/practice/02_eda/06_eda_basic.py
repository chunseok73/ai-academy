# 25권 · 6 실습 6 데이터 처음 살펴보기(수업 tf01_eda)
from pathlib import Path
import pandas as pd

pd.set_option("display.width", 130)
pd.set_option("display.max_columns", None)
df = pd.read_csv(Path(__file__).parent.parent / "data" / "movies_dataset.csv")

print("=== 데이터 크기 ===")
print(df.shape)
print("=== 열 목록 ===")
print(df.columns.tolist())
print("=== 첫 3행 (행과 열을 바꿔 보기) ===")
print(df.head(3).T)                     # .T: 열이 많아 옆으로 길 때 세로로 보기
print("=== 열마다 빈 값 개수 ===")
print(df.isnull().sum().to_string())
print("=== 몇 가지 다른 값이 있나 ===")
print(df.nunique().to_string())
