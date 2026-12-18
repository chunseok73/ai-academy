# 24권 · 배포할 프로젝트의 settings.py (23권 5 실습 26과 같은 DEPLOY 방식 + 오류 기록)
import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured

BASE_DIR = Path(__file__).resolve().parent.parent

DEPLOY = os.environ.get("DEPLOY", "False") == "True"   # 서버에서는 WSGI 파일이 True로 정함

DEBUG = not DEPLOY
if DEPLOY:
    ALLOWED_HOSTS = ["myid.pythonanywhere.com"]
    CSRF_TRUSTED_ORIGINS = ["https://myid.pythonanywhere.com"]
    SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "")
    if not SECRET_KEY:
        raise ImproperlyConfigured("배포에서는 DJANGO_SECRET_KEY 환경 변수가 필요합니다")
else:
    ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
    SECRET_KEY = "django-insecure-dev-only-key"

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
STATIC_ROOT = BASE_DIR / "staticfiles"
MAX_UPLOAD_MB = 2 if DEPLOY else 5
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# 500 오류가 나면 그 내용을 표준 오류(stderr)로 남김. 서버는 이것을 Error log 파일에 모아 둠
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "handlers": {"console": {"class": "logging.StreamHandler"}},
    "loggers": {"django.request": {"handlers": ["console"], "level": "ERROR", "propagate": False}},
}
