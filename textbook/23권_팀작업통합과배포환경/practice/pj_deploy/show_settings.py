# 23권 · 5 실습 26 지금 설정 값 보기
# 사용법: pj_deploy 폴더에서  py show_settings.py   (배포 설정은 환경 변수 DEPLOY=True)
import importlib
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
try:
    s = importlib.import_module("config.settings")
except Exception as e:
    print("설정을 읽지 못함:", type(e).__name__, "-", e)
else:
    print("DEPLOY        =", s.DEPLOY)
    print("DEBUG         =", s.DEBUG)
    print("ALLOWED_HOSTS =", s.ALLOWED_HOSTS)
    print("CSRF_TRUSTED  =", getattr(s, "CSRF_TRUSTED_ORIGINS", "(없음)"))
    print("SECRET_KEY    =", s.SECRET_KEY[:12] + "...", f"({len(s.SECRET_KEY)}글자)")
    print("STATIC_ROOT   =", s.STATIC_ROOT.name)
    print("MAX_UPLOAD_MB =", s.MAX_UPLOAD_MB)
