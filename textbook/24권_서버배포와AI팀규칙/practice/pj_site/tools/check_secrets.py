# 커밋하려는 내용에 비밀 정보가 들어 있는지 검사합니다.
# 사용법: py tools/check_secrets.py 파일...      (파일 검사)
#         py tools/check_secrets.py --staged     (git add 한 변경 중 더해진 줄만 검사: pre-commit 훅에서 씀)
import re
import subprocess
import sys

PATTERNS = [
    (r"SECRET_KEY\s*=\s*['\"][^'\"]{20,}['\"]", "SECRET_KEY 값"),
    (r"(?i)password\s*=\s*['\"][^'\"]+['\"]", "비밀번호"),
    (r"sk-[A-Za-z0-9_-]{10,}", "API 키(sk-...)"),
]
ALLOW = "django-insecure-"          # 개발용 키는 괜찮음


def scan(lines):
    found = []
    for where, line in lines:
        for pat, name in PATTERNS:
            if re.search(pat, line) and ALLOW not in line:
                found.append((where, name, line.strip()))
    return found


if len(sys.argv) > 1 and sys.argv[1] == "--staged":
    diff = subprocess.run(["git", "diff", "--cached", "-U0"], capture_output=True, text=True, encoding="utf-8").stdout
    lines, current = [], ""
    for line in diff.splitlines():
        if line.startswith("+++ b/"):
            current = line[6:]
        elif line.startswith("+") and not line.startswith("+++"):
            lines.append((current, line[1:]))
else:
    lines = []
    for name in sys.argv[1:]:
        with open(name, encoding="utf-8") as f:
            lines += [(f"{name}:{n}", t) for n, t in enumerate(f, 1)]

found = scan(lines)
for where, name, text in found:
    print(f"비밀 정보 의심: {where} [{name}] {text}")
if found:
    print("커밋을 멈춥니다. 비밀 값은 .env나 서버 설정에 두세요.")
    sys.exit(1)
print("비밀 정보 없음")
