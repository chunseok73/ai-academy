# 17권 · 4 실습 29 내가 만든 cars 페이지 확인하기
# views.py·urls.py·templates/cars.html을 다 만든 뒤 이 파일을 실행합니다.
from study_client import show

r = show("/studyapp/cars/", body=False)
html = r.content.decode("utf-8")
if r.status_code == 200 and "2대" in html:
    print(html)
    print("성공")
else:
    print("아직: 상태 코드가 200인지, 화면에 '2대'가 있는지 확인하세요")
