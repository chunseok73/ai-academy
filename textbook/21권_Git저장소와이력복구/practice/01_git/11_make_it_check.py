# 21권 · 5 실습 11 내가 만든 저장소 확인하기 (읽기만 하고 아무것도 바꾸지 않습니다)
# 사용법: py 11_make_it_check.py 저장소폴더   (폴더를 안 주면 지금 폴더의 my-repo)
import subprocess
import sys
from pathlib import Path

repo = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd() / "my-repo"


def git(*args):
    r = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8")
    return r.stdout.strip()


if not (repo / ".git").is_dir():
    print(f"아직: {repo.name} 폴더가 없거나 git init을 하지 않았습니다")
    sys.exit()
messages = git("log", "--format=%s").splitlines()
checks = [
    ("이 저장소에만 user.name 설정(--local)", git("config", "--local", "user.name") != ""),
    ("커밋 3개 이상", len(messages) >= 3),
    (".gitignore가 커밋되어 있음", ".gitignore" in git("ls-files").splitlines()),
    ("test.log는 무시됨", git("check-ignore", "test.log") == "test.log"),
    ("revert로 되돌린 커밋이 있음", any(m.startswith("Revert") for m in messages)),
    ("작업 폴더가 깨끗함(커밋 안 한 변경 없음)", git("status", "--porcelain") == ""),
]
for name, ok in checks:
    print("O" if ok else "X", name)
print("커밋 메시지:", messages)
print("성공" if all(ok for _, ok in checks) else "아직: X 표시된 항목을 확인하세요")
