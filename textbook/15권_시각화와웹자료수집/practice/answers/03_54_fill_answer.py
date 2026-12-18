# 15권 · 3 실습 54 해답
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "08_web"))   # local_site.py가 있는 폴더
import requests
from bs4 import BeautifulSoup
from local_site import start

base = start()
r = requests.get(base + "/ranking.html", timeout=5)
r.encoding = "utf-8"
soup = BeautifulSoup(r.text, "html.parser")

items = soup.select("#keywords > li")
words = []
for li in items:
    span = li.select_one(".word")
    if span:
        words.append(span.get_text(strip=True))

print("li 개수:", len(items))
print("검색어:", words)
