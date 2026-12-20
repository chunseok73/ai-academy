# 11 실습 43 · requirements.txt 만들기: 프로젝트 코드가 import하는 것만 골라 지금 버전으로 고정
# pip freeze는 가상환경에 깔린 것을 모두(이 교재의 _pyenv는 수십 개) 적어 버리므로, 코드에서 거꾸로 찾습니다.
import ast
import sys
from importlib.metadata import packages_distributions, version
from pathlib import Path

PROJECT = Path(__file__).with_name("project")


def imports_of(path):
    """파일 하나의 최상위 import 이름들 (from . import 같은 상대 import는 뺌)"""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    names = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            names |= {a.name.split(".")[0] for a in node.names}
        elif isinstance(node, ast.ImportFrom) and node.level == 0:
            names.add(node.module.split(".")[0])
    return names


found = {}
for p in sorted(PROJECT.rglob("*.py")):
    for name in imports_of(p):
        found.setdefault(name, set()).add(p.relative_to(PROJECT).as_posix())
local = {p.name for p in PROJECT.iterdir() if p.is_dir()} | {p.stem for p in PROJECT.glob("*.py")}
dist = packages_distributions()            # 'dotenv' -> ['python-dotenv'] 처럼 import 이름 -> 설치 이름
reqs, rows = set(), []
for name in sorted(found):
    if name in sys.stdlib_module_names:
        kind = "파이썬 기본"
    elif name in local:
        kind = "프로젝트 안"
    else:
        kind = "설치 필요"
        for d in dist.get(name, [name]):
            reqs.add(f"{d}=={version(d)}")
    rows.append((name, kind, ", ".join(sorted(found[name]))[:50]))
for name, kind, where in rows:
    print(f"  {name:12} {kind:6} {where}")

# TestClient는 httpx를 import 안에서 씀: 코드에 'import httpx'가 없어도 필요함
hidden = {"httpx": "fastapi.testclient가 안에서 씀"}
for d, why in hidden.items():
    reqs.add(f"{d}=={version(d)}")
    print(f"  {d:12} 숨은 의존 {why}")
text = "# 59권 project 실행에 필요한 패키지 (43_requirements.py가 만듦)\n" + "\n".join(sorted(reqs, key=str.lower)) + "\n"
(PROJECT / "requirements.txt").write_text(text, encoding="utf-8")
print("\nproject/requirements.txt\n" + text)
