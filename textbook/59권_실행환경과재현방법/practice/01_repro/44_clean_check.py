# 11 실습 44 · 재현 시험: (1) 빈 가상환경에서 무엇이 모자라는지 (2) 깨끗한 복사본이 이 폴더 밖에 기대지 않는지
# 인터넷에서 아무것도 내려받지 않습니다. 빈 가상환경은 pip 없이 만들어 바로 지웁니다.
import os
import shutil
import subprocess
import sys
import venv
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE / "project"
OUT = HERE / "_out"
BARE = OUT / "bare_venv"
CLEAN = OUT / "clean_copy"

print("[1] 빈 가상환경(패키지 없음)에서 requirements.txt의 이름들을 import")
if BARE.exists():
    shutil.rmtree(BARE)
venv.create(BARE, with_pip=False)
bare_py = BARE / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
reqs = [line.split("==")[0] for line in (PROJECT / "requirements.txt").read_text(encoding="utf-8").splitlines()
        if line and not line.startswith("#")]
IMPORT_NAME = {"python-dotenv": "dotenv"}
for d in reqs:
    name = IMPORT_NAME.get(d, d)
    r = subprocess.run([str(bare_py), "-c", f"import {name}"], capture_output=True, text=True)
    print(f"  {d:12} {'있음' if r.returncode == 0 else '없음 -> pip install -r requirements.txt로 설치해야 함'}")
r = subprocess.run([str(bare_py), "-c", "import json, sqlite3, unittest, random; print('기본 모듈 OK')"],
                   capture_output=True, text=True, encoding="utf-8")
print("  파이썬 기본 모듈:", r.stdout.strip())
shutil.rmtree(BARE)

print("\n[2] 깨끗한 복사본: __pycache__, .env 없이 복사해 다른 폴더에서 시험과 데모 실행")
if CLEAN.exists():
    shutil.rmtree(CLEAN)
shutil.copytree(PROJECT, CLEAN, ignore=shutil.ignore_patterns("__pycache__", ".env", "_out"))
files = sorted(p.relative_to(CLEAN).as_posix() for p in CLEAN.rglob("*") if p.is_file())
print(f"  복사한 파일 {len(files)}개:", ", ".join(files))
for title, args in [("시험", ["-m", "unittest", "discover", "-s", "tests", "-t", "."]), ("데모", ["run_demo.py"])]:
    r = subprocess.run([sys.executable, "-X", "utf8", "-E", "-s", *args], cwd=CLEAN, capture_output=True, text=True,
                       encoding="utf-8", env={"SYSTEMROOT": os.environ.get("SYSTEMROOT", ""), "PYTHONWARNINGS": "ignore"})
    last = (r.stdout.strip() or r.stderr.strip()).splitlines()[-1]
    print(f"  {title}: 종료 코드 {r.returncode}, 마지막 줄: {last}")
shutil.rmtree(CLEAN)
print("\n-E(PYTHON으로 시작하는 환경 변수 무시), -s(사용자 site 무시), 거의 빈 환경 변수로도 돌아가면\n"
      "이 폴더 밖의 설정이나 내 PC에만 있는 파일에 기대지 않는다는 뜻")
