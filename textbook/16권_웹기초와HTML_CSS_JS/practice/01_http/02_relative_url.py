# 16권 · 4 실습 2 상대 주소는 어디로 갈까?
# 수업의 a 태그·form·fetch에 쓴 주소("../", "login_ok/" 등)를 지금 페이지 주소에 붙여 봅니다.
from urllib.parse import urljoin

pairs = [
    ("http://127.0.0.1:8000/soosapp/upload/list/", "../"),
    ("http://127.0.0.1:8000/soosapp/upload/list/", "../../"),
    ("http://127.0.0.1:8000/soosapp/upload/list/", "../delete/3/"),
    ("http://127.0.0.1:8000/soosapp/login/", "login_ok/"),
    ("http://127.0.0.1:8000/soosapp/login", "login_ok/"),
    ("http://127.0.0.1:8000/soosapp/chart/", "chart_data/"),
    ("http://127.0.0.1:8000/soosapp/upload/list/", "/static/js/trim.js"),
]
for page, link in pairs:
    print(page.replace("http://127.0.0.1:8000", ""), "+", link, "→", urljoin(page, link).replace("http://127.0.0.1:8000", ""))
