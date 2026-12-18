# 22권 · 5 실습 20 빈칸 완성: 원격 저장소 하나를 두 사람(a, b)이 함께 쓰기
# 임시 폴더 안에 원격(bare) 저장소와 두 사람의 복사본을 만들어 쓰고 마지막에 지웁니다.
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


def set_user(repo, name, email):
    """이 저장소에만 이름·이메일을 정합니다(--global을 쓰지 않음)."""
    git(repo, "config", "user.name", name)
    git(repo, "config", "user.email", email)


def remove(folder):
    """.git 안의 읽기 전용 파일까지 지웁니다."""
    shutil.rmtree(folder, onexc=lambda f, p, e: (os.chmod(p, stat.S_IWRITE), f(p)))


top = Path(tempfile.mkdtemp(prefix="git_team_"))
git(top, "init", "-q", "--bare", "remote.git")          # GitHub 대신 쓰는 원격 저장소
git(top, "clone", "-q", "remote.git", "a")
a, b = top / "a", top / "b"
set_user(a, "팀장", "leader@example.com")
(a / "memo.txt").write_text("1\n", encoding="utf-8")
git(a, "add", "memo.txt")
git(a, "commit", "-q", "-m", "메모 1")
git(a, "push", "-q", "-u", "origin", "master")

git(top, "clone", "-q", "remote.git", "b")
set_user(b, "팀원", "member@example.com")

with open(a / "memo.txt", "a", encoding="utf-8") as f:
    f.write("2\n")
git(a, "commit", "-q", "-am", "메모 2")
                                                        # 빈칸 1: a의 커밋을 원격에 올리는 줄을 넣기
git(b, "pull", "-q", "origin", "master")
print("(1) b의 memo:", (b / "memo.txt").read_text(encoding="utf-8").split())

git(b, "checkout", "-q", "-b", "fix")
with open(b / "memo.txt", "a", encoding="utf-8") as f:
    f.write("3\n")
git(b, "commit", "-q", "-am", "메모 3")
git(b, "checkout", "-q", "fix")                         # 빈칸 2: 합치기 전에 받는 쪽 브랜치로 이동하기
git(b, "merge", "-q", "fix")
print("(2) b의 지금 브랜치:", git(b, "branch", "--show-current"))
print("(3) b master의 memo:", git(b, "show", "master:memo.txt").split())

git(b, "push", "-q", "origin", "master")
git(a, "pull", "-q", "origin", "master")
print("(4) a의 memo:", (a / "memo.txt").read_text(encoding="utf-8").split())
remove(top)
