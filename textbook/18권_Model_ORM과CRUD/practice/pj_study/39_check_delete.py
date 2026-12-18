# 18권 · 4 실습 39 삭제: GET으로는 안 지우고 POST로만
from study_client import names, show

show("/studyapp/delete/9/", body=False)
print("GET 뒤:", len(names()), "명")
show("/studyapp/delete/9/", "post", body=False)
print("POST 뒤:", len(names()), "명,", names()[-1])
show("/studyapp/delete/9/", "post", body=False)        # 이미 지운 번호
