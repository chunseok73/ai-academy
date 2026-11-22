import os
import secrets

# 기존 settings.py를 읽는 데 필요한 값입니다. 로컬 시험에만 사용합니다.
os.environ.setdefault("DJANGO_SECRET_KEY", secrets.token_urlsafe(48))
os.environ.setdefault("DB_PASSWORD", "not-used-locally")

from .settings import *  # noqa: F403,F401

# 이 설정 파일을 지정해 실행할 때만 집 노트북의 SQLite를 사용합니다.
DEBUG = True
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": BASE_DIR / "db.sqlite3",
    }
}