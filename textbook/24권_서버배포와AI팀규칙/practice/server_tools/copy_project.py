# 24권 · 프로젝트 폴더 복사 (만들어지는 파일은 빼고)
# 사용법: py copy_project.py 원본폴더 새폴더
import shutil
import sys

shutil.copytree(sys.argv[1], sys.argv[2],
                ignore=shutil.ignore_patterns("__pycache__", "staticfiles", "media", "db.sqlite3", ".env"))
print(sys.argv[2].replace("\\", "/").split("/")[-1], "폴더를 만들었습니다")
