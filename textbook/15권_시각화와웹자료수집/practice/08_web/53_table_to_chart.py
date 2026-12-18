# 15권 · 3 실습 53 표 수집 → DataFrame → 차트 (수업 08/24의 종가 수집과 같은 순서)
# 연습 사이트의 "연습전자(가상)"는 이 교재가 만든 가상 자료입니다.
from io import StringIO
import matplotlib.pyplot as plt
import pandas as pd
import requests
from bs4 import BeautifulSoup
from local_site import start

base = start()
url = base + "/price.html?page=1"
source = requests.get(url, timeout=5).content.decode("utf-8")

# (1) 첫 번째 종가 꺼내기
soup = BeautifulSoup(source, "lxml")
span_today = soup.find("span", class_="tah p11")
print("#최근 종가:", span_today.text)

# (2) 마지막 페이지 번호 꺼내기
a_href = soup.find("td", class_="pgRR").a["href"]
last_page = a_href.split("=")[-1]
print("#마지막 페이지:", a_href, "→", last_page)

# (3) 모든 페이지의 표를 읽어 합치기
pages = []
for page in range(1, int(last_page) + 1):
    source = requests.get(f"{base}/price.html?page={page}", timeout=5).content.decode("utf-8")
    pages.append(pd.read_html(StringIO(source), header=0)[0])
df = pd.concat(pages, ignore_index=True)

# (4) 빈 행 지우고 날짜 순서로
print("#사이즈(1)", len(df))
df = df.dropna()
print("#사이즈(2)", len(df))
df = df.sort_values(by="날짜", ascending=True)
print(df.head(3).to_string())

# (5) 차트
plt.rcParams["font.family"] = "Malgun Gothic"   # 한글 글꼴(Windows의 맑은 고딕)
plt.rcParams["axes.unicode_minus"] = False       # 음수 기호가 네모로 보이는 것 막기
plt.figure(figsize=(7, 3))
plt.title("연습전자(가상) 종가")
plt.xticks(rotation=45)
plt.plot(df["날짜"], df["종가"], "ro-")
plt.grid(color="gray", linestyle="--")
plt.tight_layout()
plt.show()
