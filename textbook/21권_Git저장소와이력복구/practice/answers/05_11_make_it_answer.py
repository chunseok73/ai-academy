# 21권 · 5 실습 11 해답 확인
# 05_11_make_it_answer.txt의 명령을 임시 폴더에서 그대로 실행한 뒤 11_make_it_check.py로 확인하고, 임시 폴더를 지웁니다.
import runpy
import shutil
import sys
import os
import stat
import subprocess
import tempfile
from pathlib import Path


def git(repo, *args):
    """repo 폴더에서 git 명령을 실행하고 출력 글자를 돌려줍니다."""
    r = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8")
    return (r.stdout + r.stderr).strip()


def new_repo(prefix):
    """임시 폴더에 저장소를 만들고 이 저장소에만 이름·이메일을 정합니다(--global을 쓰지 않음)."""
    repo = Path(tempfile.mkdtemp(prefix=prefix))
    git(repo, "init", "-q")
    git(repo, "config", "user.name", "학습자")
    git(repo, "config", "user.email", "learner@example.com")
    return repo


def remove(repo):
    """.git 안의 읽기 전용 파일까지 지웁니다."""
    shutil.rmtree(repo, onexc=lambda f, p, e: (os.chmod(p, stat.S_IWRITE), f(p)))

HERE = Path(__file__).parent
repo = new_repo("my-repo_")
shutil.copytree(HERE.parent / "00_start", repo, dirs_exist_ok=True)
git(repo, "add", "--all")
git(repo, "commit", "-q", "-m", "첫 번째 커밋")
shutil.copy(HERE.parent / "02_edits" / "gitignore.txt", repo / ".gitignore")
git(repo, "add", ".gitignore")
git(repo, "commit", "-q", "-m", "gitignore 추가")
shutil.copy(HERE.parent / "02_edits" / "calc_bad.py", repo / "calc.py")
git(repo, "commit", "-q", "-am", "잘못 고친 커밋")
git(repo, "revert", "--no-edit", "HEAD")
sys.argv = ["11_make_it_check.py", str(repo)]
runpy.run_path(str(HERE.parent / "01_git" / "11_make_it_check.py"), run_name="__main__")
remove(repo)
