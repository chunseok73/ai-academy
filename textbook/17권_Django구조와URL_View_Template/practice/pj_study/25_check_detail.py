# 17권 · 4 실습 25 주소 변환기 <int:id>와 404
from study_client import show

show("/studyapp/address/3/")
show("/studyapp/address/9/", body=False)
show("/studyapp/address/abc/", body=False)
