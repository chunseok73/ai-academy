# 23권 · 5 실습 31 배포 설정 확인하기 (파일을 읽기만 하고 바꾸지 않습니다)
# 사용법: py 31_make_it_check.py 프로젝트폴더   (폴더를 안 주면 이 파일 옆의 pj_mine)
#   개발(DEPLOY 없음)과 배포(DEPLOY=True, 연습용 DJANGO_SECRET_KEY)로 settings.py를 각각 따로 읽어 봅니다.
import json
import os
import subprocess
import sys
from pathlib import Path

proj = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "pj_mine"
KEY = "check-only-secret-key-0123456789-abcdefghijklmnopqrstuvwxyz"
READ = """
import json, sys
sys.path.insert(0, ".")
try:
    import config.settings as s
    print(json.dumps({k: str(getattr(s, k, None)) if k == "STATIC_ROOT" else getattr(s, k, None)
                      for k in ["DEBUG", "ALLOWED_HOSTS", "CSRF_TRUSTED_ORIGINS", "SECRET_KEY", "STATIC_ROOT", "MAX_UPLOAD_MB"]}))
except Exception as e:
    print(json.dumps({"error": type(e).__name__}))
"""


def read(deploy):
    env = {k: v for k, v in os.environ.items() if k not in ("DEPLOY", "DJANGO_SECRET_KEY")}
    if deploy:
        env.update(DEPLOY="True", DJANGO_SECRET_KEY=KEY)
    r = subprocess.run([sys.executable, "-c", READ], cwd=proj, env=env, capture_output=True, text=True, encoding="utf-8")
    return json.loads(r.stdout or "{}")


if not (proj / "config" / "settings.py").is_file():
    print(f"아직: {proj.name}/config/settings.py가 없습니다")
    sys.exit()
dev, dep = read(False), read(True)
req = (proj / "requirements.txt").read_text(encoding="utf-8") if (proj / "requirements.txt").exists() else ""
ign = (proj / ".gitignore").read_text(encoding="utf-8").split() if (proj / ".gitignore").exists() else []
checks = [
    ("개발: DEBUG가 True이고 127.0.0.1 허용", dev.get("DEBUG") is True and "127.0.0.1" in (dev.get("ALLOWED_HOSTS") or [])),
    ("배포: DEBUG가 False", dep.get("DEBUG") is False),
    ("배포: ALLOWED_HOSTS에 서버 주소가 있고 '*'는 없음", bool(dep.get("ALLOWED_HOSTS")) and "*" not in dep["ALLOWED_HOSTS"]),
    ("배포: CSRF_TRUSTED_ORIGINS가 https://로 시작", bool(dep.get("CSRF_TRUSTED_ORIGINS")) and all(str(o).startswith("https://") for o in dep["CSRF_TRUSTED_ORIGINS"])),
    ("배포: SECRET_KEY를 환경 변수에서 읽음", dep.get("SECRET_KEY") == KEY and dev.get("SECRET_KEY") not in (None, KEY)),
    ("STATIC_ROOT가 정해져 있음", dev.get("STATIC_ROOT") not in (None, "None")),
    ("업로드 크기: 개발 5MB, 배포 2MB", dev.get("MAX_UPLOAD_MB") == 5 and dep.get("MAX_UPLOAD_MB") == 2),
    ("requirements.txt에 Django==버전", "Django==" in req),
    (".gitignore에 db.sqlite3와 staticfiles/", "db.sqlite3" in ign and any(x.strip("/") == "staticfiles" for x in ign)),
]
for name, ok in checks:
    print("O" if ok else "X", name)
print("성공" if all(ok for _, ok in checks) else "아직: X 표시된 항목을 확인하세요")
