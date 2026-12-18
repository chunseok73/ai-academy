# 17권 · 4 실습 26 GET 검색, POST 폼, CSRF
import re
from django.test import Client
from study_client import show

show("/studyapp/search/", data={"q": "서울"})
show("/studyapp/write/write_ok/", body=False)                     # 주소만 열면 GET

strict = Client(enforce_csrf_checks=True)                         # 실제 브라우저처럼 CSRF 검사
r = show("/studyapp/write/write_ok/", "post", {"name": "강감찬", "addr": "인천시"}, body=False, c=strict)
print("  → csrf_token 없이 POST:", r.reason_phrase)

page = strict.get("/studyapp/write/").content.decode("utf-8")
token = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', page).group(1)
print("폼 안의 숨은 칸: csrfmiddlewaretoken (값", len(token), "글자)")
show("/studyapp/write/write_ok/", "post", {"name": "강감찬", "addr": "인천시", "csrfmiddlewaretoken": token}, c=strict)
