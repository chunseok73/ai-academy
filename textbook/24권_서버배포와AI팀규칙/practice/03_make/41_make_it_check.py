# 24권 · 5 실습 41 팀 규칙 파일 확인하기 (읽기만 함)
# 사용법: py 41_make_it_check.py 폴더   (폴더를 안 주면 이 파일 옆의 my_team)
import re
import sys
from pathlib import Path

top = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parent / "my_team"
rule = next((top / n for n in ("AGENTS.md", "CLAUDE.md") if (top / n).is_file()), None)
text = rule.read_text(encoding="utf-8") if rule else ""


def section(name):
    m = re.search(r"^##\s*" + name + r".*?$(.*?)(?=^##|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


env_ex = (top / ".env.example").read_text(encoding="utf-8") if (top / ".env.example").is_file() else ""
ign = (top / ".gitignore").read_text(encoding="utf-8").split() if (top / ".gitignore").is_file() else []
values = dict(l.split("=", 1) for l in env_ex.splitlines() if "=" in l and not l.startswith("#"))
SECRET = [r"SECRET_KEY\s*=\s*\S{20,}", r"(?i)password\s*[=:]\s*\S+", r"sk-[A-Za-z0-9_-]{10,}", r"[\w.]+@[\w-]+\.(com|net)"]
checks = [
    ("규칙 파일(AGENTS.md 또는 CLAUDE.md)이 있음", rule is not None),
    ("프로젝트 개요·실행·테스트·수정 금지·코딩 규칙 다섯 칸", all(section(s).strip() for s in ["프로젝트 개요", "실행", "테스트", "수정 금지", "코딩 규칙"])),
    ("실행에 runserver, 테스트에 manage.py test", "runserver" in section("실행") and "manage.py test" in section("테스트")),
    ("수정 금지에 .env", ".env" in section("수정 금지")),
    ("규칙 파일에 비밀 값·개인 메일이 없음", rule is not None and not any(re.search(p, text) for p in SECRET)),
    (".env.example에 DJANGO_SECRET_KEY 이름만(값은 비움)", "DJANGO_SECRET_KEY" in values and values["DJANGO_SECRET_KEY"].strip() == ""),
    (".gitignore에 .env", ".env" in ign),
]
for name, ok in checks:
    print("O" if ok else "X", name)
print("성공" if all(ok for _, ok in checks) else "아직: X 표시된 항목을 확인하세요")
