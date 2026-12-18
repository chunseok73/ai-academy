# 16권 · 4 실습 8 해답
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "01_http"))   # mini_web.py가 있는 폴더
import requests
from mini_web import start

base = start()
r = requests.get(base + "/chart/chart_data/", timeout=5)
r.raise_for_status()
print("상태:", r.status_code, r.headers["Content-Type"])

d = r.json()
for label, n in zip(d["labels"], d["data"]):
    print(f"{label} {n}명")
print(f"합계: {sum(d['data'])}명")
top = d["labels"][d["data"].index(max(d["data"]))]
print("가장 많은 지역:", top)
