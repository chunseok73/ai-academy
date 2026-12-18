# 19권 · 4 실습 47 로그인한 사람만 볼 수 있는 페이지
from study_client import login, show

show("/studyapp/mypage/", body=False)          # 로그인 전
login(email="lee@hanmail.net")
r = show("/studyapp/mypage/", body=False)      # 로그인 후
html = r.content.decode()
print("  화면에 이순신:", "이순신" in html, "/ lee@hanmail.net:", "lee@hanmail.net" in html)
