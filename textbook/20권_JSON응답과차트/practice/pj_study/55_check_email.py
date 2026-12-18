# 20권 · 4 실습 55 이메일 중복확인 JSON (회원 2명: hong, lee)
from study_client import show

for email in ["hong@hanmail.net", "new@hanmail.net", ""]:
    show("/studyapp/check_email/?email=" + email)
