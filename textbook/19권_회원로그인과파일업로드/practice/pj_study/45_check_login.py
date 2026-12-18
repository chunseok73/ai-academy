# 19권 · 4 실습 45 로그인: 결과 0 아이디 없음, 1 비밀번호 틀림, 2 성공
import re
from study_client import login
from django.test import Client

for email, pwd in [("nobody@hanmail.net", "1234"), ("hong@hanmail.net", "9999"), ("hong@hanmail.net", "1234")]:
    c = Client()                              # 사람마다 새 브라우저
    r = login(c, email, pwd)
    words = re.findall(r"<(?:h2|p[^>]*)>(.*?)</", r.content.decode())    # 제목과 안내 글자만
    print(f"{email} / {pwd} → result {r.context['result']}:", " / ".join(words))
    print("    세션:", dict(c.session.items()))
