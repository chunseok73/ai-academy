# 24권 · 서버에 올릴 프로젝트를 zip으로 묶기 (수업 09/03: pj_django 폴더를 압축해 업로드)
# 사용법: py make_deploy_zip.py 프로젝트폴더 zip이름
#   db.sqlite3, staticfiles, media, __pycache__, .git, .env는 넣지 않습니다(서버에서 새로 만들거나 따로 둠).
import sys
import zipfile
from pathlib import Path

SKIP_DIRS = {"__pycache__", "staticfiles", "media", ".git", ".venv"}
SKIP_FILES = {"db.sqlite3", ".env"}
src, out = Path(sys.argv[1]), Path(sys.argv[2])
names = []
with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
    for p in sorted(src.rglob("*")):
        rel = p.relative_to(src)
        if p.is_dir() or SKIP_DIRS & set(rel.parts) or p.name in SKIP_FILES:
            continue
        z.write(p, rel.as_posix())
        names.append(rel.as_posix())
print(f"{out.name}: 파일 {len(names)}개")
