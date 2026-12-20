# 11 실습 57 해답 · 공개하기 전에 비밀 값, 메일, IP, 개인 경로 찾기
#   사용: py scan_secrets.py [폴더]      (폴더를 안 주면 sample_repo)
import re
import sys
from pathlib import Path

TEXT = {".py", ".md", ".txt", ".ini", ".json", ".yaml", ".yml", ".example", ".env", ".html", ".sql"}
RULES = [
    ("비밀 값", re.compile(r"\w*(key|token|secret|password)\w*\s*[=:]\s*[\"']?([^\"'\s]+)", re.I)),
    ("메일", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
    ("IP", re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")),
    ("개인 경로", re.compile(r"[A-Za-z]:\\Users\\[^\\\s]+|/home/[^/\s]+")),
]
OK_IP = {"127.0.0.1", "0.0.0.0"}


def scan(folder):
    """폴더 안 글 파일 -> [(상대 경로, 줄 번호, 종류), ...] 경로와 줄 순서"""
    folder = Path(folder)
    found = []
    for p in sorted(folder.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in TEXT and p.name not in {".env", ".env.example"}:
            continue
        for no, line in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
            for kind, rule in RULES:
                hits = [m.group() for m in rule.finditer(line)]
                if kind == "IP":
                    hits = [h for h in hits if h not in OK_IP]
                if hits:
                    found.append((p.relative_to(folder).as_posix(), no, kind))
    return sorted(found)


if __name__ == "__main__":
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("sample_repo")
    rows = scan(target)
    for path, no, kind in rows:
        print(f"  {path}:{no}  {kind}")
    print(f"찾은 곳 {len(rows)}개" + (" -> 고친 뒤 올리기" if rows else " -> 올려도 됨"))
