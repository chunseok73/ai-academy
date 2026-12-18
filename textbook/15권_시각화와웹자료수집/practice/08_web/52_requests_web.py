# 15권 · 3 실습 52 실제 웹 사이트에 한 번 요청하기 (인터넷 연결 필요)
import requests
from bs4 import BeautifulSoup

url = "https://www.python.org/"
headers = {"User-Agent": "Mozilla/5.0"}          # 브라우저처럼 보이게 하는 머리글

r = requests.get(url, headers=headers, timeout=10)
print("(1) 상태 코드:", r.status_code)
print("(2) Content-Type:", r.headers.get("Content-Type"))
print("(3) 인코딩:", r.encoding)
soup = BeautifulSoup(r.text, "html.parser")
print("(4) 제목:", soup.title.get_text(strip=True))

robots = requests.get(url + "robots.txt", headers=headers, timeout=10)
print("(5) robots.txt 상태 코드:", robots.status_code)
