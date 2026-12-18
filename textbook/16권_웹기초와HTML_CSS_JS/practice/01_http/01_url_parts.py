# 16권 · 4 실습 1 URL을 부분으로 나누기
from urllib.parse import parse_qs, quote, unquote, urlencode, urlsplit

url = "http://127.0.0.1:8000/soosapp/check_email/?email=hong%40hanmail.net&page=2#top"
u = urlsplit(url)
print("(1) scheme  :", u.scheme)
print("(2) host    :", u.hostname, "/ port:", u.port)
print("(3) path    :", u.path)
print("(4) query   :", u.query)
print("(5) fragment:", u.fragment)
print("(6) parse_qs:", parse_qs(u.query))

q = urlencode({"email": "hong@hanmail.net", "name": "홍길동"})
print("(7) urlencode:", q)
print("(8) quote:", quote("서울시 강남구"), "/ unquote:", unquote("%EC%84%9C%EC%9A%B8"))

u2 = urlsplit("https://finance.naver.com/item/sise_day.nhn?code=064400&page=1")
print("(9) 15권 시세 주소:", u2.scheme, u2.hostname, u2.port, u2.path)
