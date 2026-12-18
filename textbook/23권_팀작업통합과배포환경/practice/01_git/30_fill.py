# 23권 · 5 실습 30 빈칸 완성: 하던 작업을 잠시 치워 두고 pull 받기
# 임시 폴더 안에 원격 저장소와 두 사람(a, b)의 복사본을 만들어 쓰고 마지막에 지웁니다.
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


top = Path(tempfile.mkdtemp(prefix="git_stash_"))
git(top, "init", "-q", "--bare", "remote.git")
git(top, "clone", "-q", "remote.git", "a")
a, b = top / "a", top / "b"
set_user(a, "팀원1", "member1@example.com")
(a / "memo.txt").write_text("1\n2\n3\n", encoding="utf-8")
git(a, "add", "memo.txt")
git(a, "commit", "-q", "-m", "메모")
git(a, "push", "-q", "-u", "origin", "master")
git(top, "clone", "-q", "remote.git", "b")
set_user(b, "팀원2", "member2@example.com")

(a / "memo.txt").write_text("0\n1\n2\n3\n", encoding="utf-8")      # a는 맨 앞에 0을 더해 올림
git(a, "commit", "-q", "-am", "0 추가")
git(a, "push", "-q")

(b / "memo.txt").write_text("1\n2\n3\n4\n", encoding="utf-8")      # b는 맨 뒤에 4를 더하는 중(아직 커밋 안 함)
                                                    # 빈칸 1: pull 하기 전에 하던 작업을 잠시 치워 두는 줄을 넣기
git(b, "pull", "-q")
git(b, "stash", "drop")                             # 빈칸 2: 치워 둔 작업을 다시 꺼내 합치는 명령으로
print("(1) b의 커밋 수:", git(b, "rev-list", "--count", "HEAD"))
print("(2) b의 memo:", (b / "memo.txt").read_text(encoding="utf-8").split())
print("(3) 남은 stash 수:", len(git(b, "stash", "list").splitlines()))
remove(top)
