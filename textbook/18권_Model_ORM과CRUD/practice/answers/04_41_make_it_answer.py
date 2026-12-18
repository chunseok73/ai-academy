# 18권 · 4 실습 41 해답 확인
# 해답 파일(answers/04_41)을 pj_study에 붙인 것처럼 바꿔서 /studyapp/search/?q=서울 을 요청합니다.
# (pj_study 파일은 고치지 않습니다. 직접 만들 때는 views.py·urls.py·templates에 넣습니다)
import sys
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE.parent / "pj_study"))
sys.path.insert(0, str(HERE / "04_41"))
from study_client import show                    # Django 설정과 9명 준비까지
from django.conf import settings
from django.test import override_settings
from django.urls import clear_url_caches, path
import search_views
import studyapp.urls

studyapp.urls.urlpatterns.append(path("search/", search_views.search, name="search"))
clear_url_caches()
tpl = dict(settings.TEMPLATES[0], DIRS=[str(HERE / "04_41" / "templates")])
with override_settings(TEMPLATES=[tpl]):
    show("/studyapp/search/?q=서울")
    show("/studyapp/search/?q=순", body=False)
