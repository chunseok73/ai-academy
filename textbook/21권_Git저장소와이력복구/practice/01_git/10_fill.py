# 21권 · 5 실습 10 빈칸 완성: 파이썬으로 git 명령을 차례로 실행해 보기
# 임시 폴더에 저장소를 만들어 쓰고 마지막에 지웁니다. 다른 폴더는 건드리지 않습니다.
import os
import shutil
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


repo = new_repo("git_fill_")
memo = repo / "memo.txt"
memo.write_text("1번째 줄\n", encoding="utf-8")
git(repo, "add", "memo.txt")
git(repo, "commit", "-q", "-m", "메모 1")

with open(memo, "a", encoding="utf-8") as f:
    f.write("2번째 줄\n")
                                                   # 빈칸 1: 커밋하기 전에 memo.txt를 스테이징하는 줄을 넣기
git(repo, "commit", "-q", "-m", "메모 2")
print("(1) 커밋 수:", git(repo, "rev-list", "--count", "HEAD"))

git(repo, "reset", "--soft", "HEAD~1")             # 빈칸 2: 마지막 커밋을 파일 내용까지 완전히 없애는 방식으로
print("(2) 상태:", git(repo, "status", "-s") or "(깨끗함)")
print("(3) memo.txt:", memo.read_text(encoding="utf-8").splitlines())
print("(4) 커밋 수:", git(repo, "rev-list", "--count", "HEAD"))
remove(repo)
