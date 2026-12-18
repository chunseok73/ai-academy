# 18권 · 4 실습 37 등록: POST → 저장 → 목록으로 이동
from study_client import names, show

print("등록 전:", len(names()), "명")
r = show("/studyapp/write/write_ok/", "post", {"name": "박찬호", "addr": "광주시"}, body=False)
print("등록 후:", len(names()), "명, 마지막:", names()[-1])
show("/studyapp/write/write_ok/", "post", {"name": "  ", "addr": "부산시"}, body=False)
print("빈 이름으로 보낸 뒤:", len(names()), "명")
show("/studyapp/write/write_ok/", body=False)          # 주소만 열면(GET) 폼으로 돌려보냄
