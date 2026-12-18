# 22권 · 5 실습 21 해답 확인
# 05_21_make_it_answer.txt의 순서를 임시 폴더에서 그대로 실행한 뒤 21_make_it_check.py로 확인하고, 임시 폴더를 지웁니다.
import runpy
import sys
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

HERE = Path(__file__).parent
top = Path(tempfile.mkdtemp(prefix="team-study_"))
git(top, "init", "-q", "--bare", "team.git")
leader, member = top / "leader", top / "member"

shutil.copytree(HERE.parent / "00_start", leader)
git(leader, "init", "-q")
set_user(leader, "팀장", "leader@example.com")
git(leader, "add", "--all")
git(leader, "commit", "-q", "-m", "팀장의 첫 커밋")
git(leader, "remote", "add", "origin", "../team.git")
git(leader, "push", "-q", "--set-upstream", "origin", "master")

git(top, "clone", "-q", "team.git", "member")
set_user(member, "팀원", "member@example.com")
git(member, "checkout", "-q", "-b", "member-work")
shutil.copy(HERE.parent / "02_edits" / "hello_team.py", member / "hello.py")
git(member, "commit", "-q", "-am", "팀원이 인사 고침")
git(member, "push", "-q", "-u", "origin", "member-work")

shutil.copy(HERE.parent / "02_edits" / "hello_leader.py", leader / "hello.py")
git(leader, "commit", "-q", "-am", "팀장이 인사 고침")
git(leader, "push", "-q")

git(member, "checkout", "-q", "master")
git(member, "pull", "-q", "origin", "master")
print("merge 결과:", git(member, "merge", "member-work").splitlines()[-1])
shutil.copy(HERE.parent / "02_edits" / "hello_fixed.py", member / "hello.py")
git(member, "add", "hello.py")
git(member, "commit", "-q", "--no-edit")
git(member, "push", "-q", "origin", "master")
git(member, "push", "-q", "origin", "--delete", "member-work")
git(member, "branch", "-q", "-d", "member-work")

git(leader, "pull", "-q", "origin", "master")
sys.argv = ["21_make_it_check.py", str(top)]
runpy.run_path(str(HERE.parent / "01_git" / "21_make_it_check.py"), run_name="__main__")
remove(top)
