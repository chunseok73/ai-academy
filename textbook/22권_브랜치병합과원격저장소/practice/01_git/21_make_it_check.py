# 22권 · 5 실습 21 내가 만든 팀 저장소 확인하기 (읽기만 하고 아무것도 바꾸지 않습니다)
# 사용법: py 21_make_it_check.py 폴더   (폴더를 안 주면 지금 폴더의 team-study)
#   폴더 안에 team.git(원격), leader(팀장 저장소), member(팀원 저장소)가 있어야 합니다.
import subprocess
import sys
from pathlib import Path

top = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.cwd() / "team-study"
remote, leader, member = top / "team.git", top / "leader", top / "member"


def git(repo, *args):
    r = subprocess.run(["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8")
    return r.stdout.strip()


missing = [p.name for p in (remote, leader, member) if not p.is_dir()]
if missing:
    print(f"아직: {top.name} 폴더 안에 {', '.join(missing)} 폴더가 없습니다")
    sys.exit()
head = git(remote, "rev-parse", "master")
checks = [
    ("team.git은 원격용(bare) 저장소", git(remote, "rev-parse", "--is-bare-repository") == "true"),
    ("leader와 member의 origin이 team.git", all(git(r, "remote", "get-url", "origin").rstrip("/").endswith("team.git") for r in (leader, member))),
    ("두 저장소 모두 이 저장소에만 user.name 설정", all(git(r, "config", "--local", "user.name") for r in (leader, member))),
    ("원격 master에 병합 커밋이 있음", int(git(remote, "rev-list", "--merges", "--count", "master") or 0) >= 1),
    ("충돌 표시(<<<<<<<)가 남지 않음", git(remote, "grep", "-c", "<<<<<<<", "master") == ""),
    ("leader가 pull해서 원격 master와 같음", head != "" and git(leader, "rev-parse", "master") == head),
    ("member도 원격 master와 같음", head != "" and git(member, "rev-parse", "master") == head),
    ("두 작업 폴더 모두 깨끗함", all(git(r, "status", "--porcelain") == "" for r in (leader, member))),
]
for name, ok in checks:
    print("O" if ok else "X", name)
print("원격 master 기록:", git(remote, "log", "--format=%s", "master").splitlines())
print("성공" if all(ok for _, ok in checks) else "아직: X 표시된 항목을 확인하세요")
