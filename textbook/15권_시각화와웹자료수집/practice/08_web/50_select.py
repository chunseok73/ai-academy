# 15권 · 3 실습 50 CSS 선택자(select)로 목록 꺼내기
from pathlib import Path
from bs4 import BeautifulSoup

SITE = Path(__file__).parent.parent / "site"
source = (SITE / "ranking.html").read_text(encoding="utf-8")
soup = BeautifulSoup(source, "html.parser")

print("(1) 첫째 li:", soup.select_one("#keywords > li:nth-child(1)"))
results = soup.select("#keywords > li")          # li 태그들의 리스트
print("(2) li 개수:", len(results))
for li in results:
    span = li.select_one(".word")
    if span:
        print("   ", li.select_one(".num").get_text(strip=True), span.get_text(strip=True))
    else:
        print("    (.word 없음, 건너뜀)", li.get_text(strip=True))
