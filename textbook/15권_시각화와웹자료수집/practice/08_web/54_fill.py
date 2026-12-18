# 15권 · 3 실습 54 빈칸 완성: 연습 사이트의 인기 검색어 모으기
import requests
from bs4 import BeautifulSoup
from local_site import start

base = start()
r = requests.get(base + "/ranking.html", timeout=5)
r.encoding = "utf-8"
soup = BeautifulSoup(r.text, "html.parser")

items = []              # 빈칸 1: soup.select로 #keywords 바로 아래의 li를 모두 고르기
words = []
for li in items:
    span = li.select_one(".word")
    if span:
        words.append(None)      # 빈칸 2: span의 글자를 앞뒤 공백 없이 꺼내기

print("li 개수:", len(items))
print("검색어:", words)
