# 15권 · 3 실습 51 Requests로 요청하고 응답 살펴보기 (내 PC 안의 연습 사이트)
import requests
from bs4 import BeautifulSoup
from local_site import start

base = start()                                   # 연습 서버 켜기
r = requests.get(base + "/index.html", timeout=5)
print("(1) 상태 코드:", r.status_code, r.ok)
print("(2) Content-Type:", r.headers["Content-Type"])
print("(3) requests가 정한 인코딩:", r.encoding)

wrong = BeautifulSoup(r.text, "html.parser").title.text
print("(4) 그대로 읽은 제목이 '연습 사이트'인가:", wrong == "연습 사이트", "/ 글자 수", len(wrong))

r.encoding = "utf-8"                             # 인코딩을 바로잡고 다시 읽기
soup = BeautifulSoup(r.text, "html.parser")
print("(5) utf-8로 읽은 제목:", soup.title.text)
print("(6) 메뉴 링크:", [a["href"] for a in soup.select("ul.menu a")])

r2 = requests.get(base + "/nothing.html", timeout=5)
print("(7) 없는 주소:", r2.status_code, r2.ok)
