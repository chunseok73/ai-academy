# 17권 · 4 실습 29 해답 확인
# 해답 파일(answers/04_29)을 pj_study에 붙인 것처럼 바꿔서 /studyapp/cars/ 를 요청합니다.
# (pj_study 파일은 고치지 않습니다. 직접 만들 때는 views.py·urls.py·templates에 넣습니다)
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "pj_study"))
sys.path.insert(0, str(HERE / "04_29"))
from study_client import show                    # Django 설정까지 켜짐
from django.conf import settings
from django.test import override_settings
from django.urls import clear_url_caches, path
import cars_views
import studyapp.urls

studyapp.urls.urlpatterns.append(path("cars/", cars_views.cars, name="cars"))
clear_url_caches()
tpl = dict(settings.TEMPLATES[0], DIRS=[str(HERE / "04_29" / "templates")])
with override_settings(TEMPLATES=[tpl]):
    r = show("/studyapp/cars/")
    print("성공" if r.status_code == 200 and "2대" in r.content.decode("utf-8") else "아직")
