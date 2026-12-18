# 24권 · PythonAnywhere의 WSGI 파일(/var/www/myid_pythonanywhere_com_wsgi.py)을 흉내 낸 파일
# 수업 09/03에서 Web 탭의 WSGI configuration file에 붙여 넣은 코드와 같은 일을 합니다.
import os
import sys
from pathlib import Path

# PythonAnywhere에서는 path = '/home/myid/soos_apps/pj_site'
# 이 교재는 _work/server 폴더를 서버로 보고, 이 파일(var/www)에서 거슬러 올라가 찾습니다.
path = str(Path(__file__).resolve().parents[2] / "home" / "myid" / "soos_apps" / "pj_site")
if path not in sys.path:
    sys.path.insert(0, path)

os.environ["DJANGO_SETTINGS_MODULE"] = "config.settings"
os.environ["DEPLOY"] = "True"                                          # 서버에서만 배포 설정
os.environ["DJANGO_SECRET_KEY"] = "server-only-secret-0123456789-abcdefghijklmnopqrstuvwxyz"  # 실제로는 아무도 모르는 긴 값

from django.core.wsgi import get_wsgi_application

application = get_wsgi_application()
