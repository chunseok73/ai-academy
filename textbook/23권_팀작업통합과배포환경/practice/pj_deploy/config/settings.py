# 23권 · 개발과 배포를 한 settings.py로 나누기 (수업 09/02의 DEPLOY 방식)
import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent

# 수업은 아래 줄을 DEPLOY = True / False로 직접 바꿨습니다.
# 이 교재는 같은 값을 환경 변수 DEPLOY로도 바꿀 수 있게 했습니다(없으면 False = 개발).
DEPLOY = os.environ.get("DEPLOY", "False") == "True"

DEBUG = not DEPLOY
if DEPLOY:
    ALLOWED_HOSTS = ["myid.pythonanywhere.com"]
    CSRF_TRUSTED_ORIGINS = ["https://myid.pythonanywhere.com"]
    SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "")   # 비밀 키는 서버에만 둠
    if not SECRET_KEY:
        raise ImproperlyConfigured("배포에서는 DJANGO_SECRET_KEY 환경 변수가 필요합니다")
else:
    ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
    SECRET_KEY = "django-insecure-dev-only-key"            # 개발용(공개돼도 되는 값)

INSTALLED_APPS = [
    "django.contrib.staticfiles",
    "hello",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [],
    "APP_DIRS": True,
    "OPTIONS": {"context_processors": ["django.template.context_processors.request"]},
}]
WSGI_APPLICATION = "config.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}

LANGUAGE_CODE = "ko-kr"
TIME_ZONE = "Asia/Seoul"
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"     # collectstatic이 모아 두는 곳(배포 서버가 여기서 내보냄)

MAX_UPLOAD_MB = 2 if DEPLOY else 5          # 수업 09/02: 서버에서는 더 작게
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
