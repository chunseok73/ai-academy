# 19권 · 4 실습 52 해답 확인
# 해답(answers/04_52/upload_views.py)의 두 함수로 주소 연결을 바꿔 놓고 52_make_it_check.py를 그대로 실행합니다.
# (pj_study 파일은 고치지 않습니다. 직접 만들 때는 uploadapp/views.py를 고칩니다)
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).parent
PJ = HERE.parent / "pj_study"
sys.path.insert(0, str(PJ))
sys.path.insert(0, str(HERE / "04_52"))
import orm_setup                                            # Django 설정 켜기
from django.urls import clear_url_caches, path
import upload_views
import uploadapp.urls

for i, p in enumerate(uploadapp.urls.urlpatterns):
    if p.name == "upload":
        uploadapp.urls.urlpatterns[i] = path("", upload_views.upload, name="upload")
    if p.name == "upload_ok":
        uploadapp.urls.urlpatterns[i] = path("upload_ok/", upload_views.upload_ok, name="upload_ok")
clear_url_caches()
runpy.run_path(str(PJ / "52_make_it_check.py"), run_name="__main__")
