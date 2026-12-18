# 24권 · 팀 규칙 파일(AGENTS.md, CLAUDE.md 등)이 갖춰야 할 내용을 확인합니다 (읽기만 함)
# 사용법: py check_rules.py 규칙파일
import re
import sys
from pathlib import Path

text = Path(sys.argv[1]).read_text(encoding="utf-8")
heads = re.findall(r"^##\s*(.+?)\s*$", text, re.M)


def section(name):
    m = re.search(r"^##\s*" + name + r".*?$(.*?)(?=^##|\Z)", text, re.M | re.S)
    return m.group(1) if m else ""


SECRET = [r"SECRET_KEY\s*=\s*\S{20,}", r"(?i)password\s*[=:]\s*\S+", r"sk-[A-Za-z0-9_-]{10,}", r"[\w.]+@[\w-]+\.(com|net)"]
checks = [
    ("프로젝트 개요가 있음", any(h.startswith("프로젝트 개요") for h in heads)),
    ("실행 방법에 runserver", "runserver" in section("실행")),
    ("테스트 명령(manage.py test)", "manage.py test" in section("테스트")),
    ("수정 금지에 .env", ".env" in section("수정 금지")),
    ("코딩 규칙이 있음", section("코딩 규칙").strip() != ""),
    ("비밀 값·개인 메일이 없음", not any(re.search(p, text) for p in SECRET)),
]
for name, ok in checks:
    print("O" if ok else "X", name)
print("통과" if all(ok for _, ok in checks) else "고칠 곳이 있습니다")
