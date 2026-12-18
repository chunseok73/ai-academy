# 23권 · GitHub에서 저장소를 만들며 ".gitignore 추가"를 고른 것과 같은 원격 저장소 만들기
# 사용법: py (이 파일 경로) remote.git
#   원격용(bare) 저장소를 만들고, .gitignore 하나가 든 첫 커밋을 넣습니다. 임시 폴더는 지웁니다.
import os
import shutil
import stat
import subprocess
import sys
import tempfile
from pathlib import Path

GITIGNORE = "__pycache__/\n*.log\n.venv/\ndb.sqlite3\nstaticfiles/\nmedia/\n"


def git(cwd, *args):
    subprocess.run(["git", *args], cwd=cwd, check=True, capture_output=True)


remote = Path(sys.argv[1] if len(sys.argv) > 1 else "remote.git").resolve()
if remote.exists():
    print("이미 있는 폴더입니다:", remote.name)
    sys.exit(1)
git(remote.parent, "init", "-q", "--bare", remote.name)
tmp = Path(tempfile.mkdtemp(prefix="github_web_"))
git(tmp, "clone", "-q", str(remote), "web")
web = tmp / "web"
git(web, "config", "user.name", "GitHub")
git(web, "config", "user.email", "noreply@example.com")
(web / ".gitignore").write_text(GITIGNORE, encoding="utf-8")
git(web, "add", ".gitignore")
git(web, "commit", "-q", "-m", "Initial commit")
git(web, "push", "-q", "origin", "master")
shutil.rmtree(tmp, onexc=lambda f, p, e: (os.chmod(p, stat.S_IWRITE), f(p)))
print(f"{remote.name}을 만들고 .gitignore가 든 첫 커밋(Initial commit)을 넣었습니다")
