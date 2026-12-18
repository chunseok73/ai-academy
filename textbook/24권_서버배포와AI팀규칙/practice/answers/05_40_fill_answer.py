# 24권 · 5 실습 40 해답: 커밋하기 전에 비밀 정보를 찾는 검사기
import re

PATTERNS = [
    (r"SECRET_KEY\s*=\s*['\"][^'\"]{20,}['\"]", "SECRET_KEY 값"),
    (r"(?i)password\s*=\s*['\"][^'\"]+['\"]", "비밀번호"),
    (r"sk-[A-Za-z0-9_-]{10,}", "API 키(sk-...)"),
]

lines = [
    'SECRET_KEY = "django-insecure-dev-only-key"',
    'DB_PASSWORD = "1234"',
    'API_KEY = "sk-practice-only-0000000000"',
    'print("안녕하세요")',
]


def scan(lines):
    found = []
    for n, line in enumerate(lines, 1):
        for pat, name in PATTERNS:
            if re.search(pat, line) and "django-insecure-" not in line:
                found.append((n, name))
    return found


found = scan(lines)
print("(1) 찾은 줄:", [n for n, _ in found])
print("(2) 종류:", [name for _, name in found])
print("(3) 커밋:", "멈춤" if found else "진행")
