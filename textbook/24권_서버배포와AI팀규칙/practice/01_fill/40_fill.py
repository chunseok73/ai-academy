# 24권 · 5 실습 40 빈칸 완성: 커밋하기 전에 비밀 정보를 찾는 검사기
import re

PATTERNS = [
    (r"SECRET_KEY\s*=\s*['\"][^'\"]{20,}['\"]", "SECRET_KEY 값"),
    (r"(?i)password\s*=\s*['\"][^'\"]+['\"]", "비밀번호"),
    # 빈칸 1: sk- 로 시작하는 API 키 모양도 찾도록 한 줄 더하기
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
            if re.search(pat, line) or "django-insecure-" in line:   # 빈칸 2: 개발용 키(django-insecure-)는 빼야 함
                found.append((n, name))
    return found


found = scan(lines)
print("(1) 찾은 줄:", [n for n, _ in found])
print("(2) 종류:", [name for _, name in found])
print("(3) 커밋:", "멈춤" if found else "진행")
