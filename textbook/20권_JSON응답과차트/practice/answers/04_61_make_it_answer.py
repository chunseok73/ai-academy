# 20권 · 4 실습 61 해답 확인
# 해답(answers/04_61)을 urls에 붙인 것처럼 바꿔 놓고 61_make_it_check.py를 그대로 실행합니다.
# (pj_study 파일은 고치지 않습니다. 직접 만들 때는 views.py·urls.py에 넣습니다)
import runpy
import sys
from pathlib import Path

HERE = Path(__file__).parent
PJ = HERE.parent / "pj_study"
sys.path.insert(0, str(PJ))
sys.path.insert(0, str(HERE / "04_61"))
import orm_setup                                            # Django 설정 켜기
from django.urls import clear_url_caches, path
import region_views
import studyapp.urls

studyapp.urls.urlpatterns.append(path("api/region/", region_views.api_region, name="api_region"))
clear_url_caches()
runpy.run_path(str(PJ / "61_make_it_check.py"), run_name="__main__")
