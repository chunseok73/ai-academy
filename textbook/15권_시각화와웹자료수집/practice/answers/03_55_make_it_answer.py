# 15권 · 3 실습 55 해답
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "08_web"))   # local_site.py가 있는 폴더
from io import StringIO
import pandas as pd
import requests
from local_site import start

base = start()
OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

pages = []
for page in [1, 2]:
    source = requests.get(f"{base}/price.html?page={page}", timeout=5).content.decode("utf-8")
    pages.append(pd.read_html(StringIO(source), header=0)[0])
df = pd.concat(pages, ignore_index=True).dropna().sort_values(by="날짜")

top = df.loc[df["종가"].idxmax()]
print("행 수:", len(df))
print(f"최고 종가: {int(top['종가'])} ({top['날짜']})")
print("종가 평균:", round(df["종가"].mean()))
df.to_csv(OUT / "prices.csv", index=False, encoding="utf-8-sig")
print("저장:", "prices.csv", (OUT / "prices.csv").exists())
