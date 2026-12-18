# 13권 · 3 실습 24 CSV를 Excel로, Excel을 CSV로 저장하기
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)                 # 저장할 폴더가 없으면 만듭니다

df = pd.read_csv(BASE / "data" / "data.csv")
df.head(5).to_excel(OUT / "data_csv.xlsx")            # (1) CSV → Excel (앞 5행만)
print("저장:", "output/data_csv.xlsx")

back = pd.read_excel(OUT / "data_csv.xlsx")           # (2) 다시 읽기
print(back)
print()

df.head(3).to_csv(OUT / "with_index.csv")             # (3) index까지 저장 (기본값)
df.head(3).to_csv(OUT / "no_index.csv", index=False)  # (4) index 빼고 저장
print("with_index.csv 첫 줄:", (OUT / "with_index.csv").read_text(encoding="utf-8").splitlines()[0])
print("no_index.csv 첫 줄  :", (OUT / "no_index.csv").read_text(encoding="utf-8").splitlines()[0])
print()
print("with_index.csv를 다시 읽으면")
print(pd.read_csv(OUT / "with_index.csv"))
