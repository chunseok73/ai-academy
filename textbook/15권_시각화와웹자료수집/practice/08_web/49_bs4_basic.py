# 15권 · 3 실습 49 BeautifulSoup으로 HTML에서 원하는 태그 꺼내기
from bs4 import BeautifulSoup

html_doc = """
<html><head><title>The Dormouse's story</title></head>
<body>
<p class="title"><b>The Dormouse's story</b></p>
<p class="story">Once upon a time there were three little sisters; and their names were
<a href="http://example.com/elsie" class="sister" id="link1">Elsie</a>,
<a href="http://example.com/lacie" class="sister" id="link2">Lacie</a> and
<a href="http://example.com/tillie" class="sister" id="link3">Tillie</a>;
and they lived at the bottom of a well.</p>
<p class="story">...</p>
"""
soup = BeautifulSoup(html_doc, "html.parser")

print("(1) title 태그:", soup.title)
print("(2) 글자만:", soup.title.text)
print("(3) 부모 태그 이름:", soup.title.parent.name)
print("(4) 첫 번째 p:", soup.p)
links = soup.find_all("a")
print("(5) a 태그 개수:", len(links))
for a in links:
    print("   ", a["id"], a.text, a.get("href"))
print("(6) id가 link3인 태그의 글자:", soup.find(id="link3").text)
print("(7) class가 story인 p 개수:", len(soup.find_all("p", class_="story")))
