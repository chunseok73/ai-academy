# 13권 · 3 실습 26 JSON 읽고 쓰기: 수업의 data.json은 data.csv와 같은 내용입니다.
from pathlib import Path
import pandas as pd

BASE = Path(__file__).parent
OUT = BASE / "output"
OUT.mkdir(exist_ok=True)

df = pd.read_json(BASE / "data" / "data.json")
print("shape:", df.shape)
print(df.head(3))
print()

small = df.head(2)
small.to_json(OUT / "records.json", orient="records", force_ascii=False, indent=1)
print("records.json 내용:")
print((OUT / "records.json").read_text(encoding="utf-8"))
