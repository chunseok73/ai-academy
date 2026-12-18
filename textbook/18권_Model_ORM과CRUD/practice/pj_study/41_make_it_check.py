# 18권 · 4 실습 41 내가 만든 검색 페이지 확인하기
# views.py·urls.py·templates/search.html을 다 만든 뒤 이 파일을 실행합니다.
from study_client import show

r = show("/studyapp/search/?q=서울", body=False)
html = r.content.decode("utf-8")
if r.status_code == 200 and "4명" in html and "안중근" in html:
    print(html.strip())
    print("성공")
else:
    print("아직: 상태 코드 200, 화면에 '4명'과 '안중근'이 있는지 확인하세요")
