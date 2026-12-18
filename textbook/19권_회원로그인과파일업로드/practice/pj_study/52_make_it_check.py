# 19권 · 4 실습 52 로그인한 사람만 업로드하게 만들었는지 확인하기
# uploadapp/views.py의 upload와 upload_ok를 고친 뒤 이 파일을 실행합니다.
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client
from study_client import client, login, show
import orm_setup
from uploadapp.models import Upload

orm_setup.reset_uploads()
guest = Client()                                          # 로그인하지 않은 브라우저
r1 = show("/uploadapp/", body=False, c=guest)
r2 = show("/uploadapp/upload_ok/", "post", {"title": "몰래", "file": SimpleUploadedFile("a.txt", b"a")}, body=False, c=guest)
login()                                                   # 홍길동으로 로그인한 브라우저
r3 = show("/uploadapp/", body=False)
to_login = lambda r: r.status_code == 302 and r.headers["Location"] == "/studyapp/login/"
print("손님이 올린 행 수:", Upload.objects.count())
if to_login(r1) and to_login(r2) and r3.status_code == 200 and Upload.objects.count() == 0:
    print("성공")
else:
    print("아직: 로그인 전에는 두 요청 모두 302로 /studyapp/login/, 로그인 후에는 200이어야 합니다")
