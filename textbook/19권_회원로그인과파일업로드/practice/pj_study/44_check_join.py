# 19권 · 4 실습 44 회원가입: 저장 → 로그인 화면으로, 잘못된 입력은 폼을 다시
from study_client import pick, show
from studyapp.models import Member

show("/studyapp/join/join_ok/", "post",
     {"email": "kim@hanmail.net", "name": "김유신", "pwd": "abcd", "phone": "0101231236"}, body=False)
m = Member.objects.get(pk="kim@hanmail.net")
print("  가입한 회원:", m, "/ 저장된 비밀번호:", m.pwd[:14] + "...")

r = show("/studyapp/join/join_ok/", "post", {"email": "hong@hanmail.net", "name": "가짜", "pwd": "0000"}, body=False)
print("  안내:", pick(r, "error"), "/ 홍길동 그대로:", Member.objects.get(pk="hong@hanmail.net").name)

r = show("/studyapp/join/join_ok/", "post", {"email": "park@hanmail.net", "name": " ", "pwd": "1"}, body=False)
print("  안내:", pick(r, "error"), "/ 입력칸에 남은 이메일:", 'value="park@hanmail.net"' in r.content.decode())
print("회원 수:", Member.objects.count())
