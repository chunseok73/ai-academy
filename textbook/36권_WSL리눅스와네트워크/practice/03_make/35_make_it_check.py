# 36권 · 8 실습 35 확인 스크립트: my_health.py의 parse_addr, check_port, report를 검사합니다
# 사용법: py 35_make_it_check.py [my_health.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
import importlib.util
import socket
import sys
from pathlib import Path

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_health.py"

opened = socket.socket()                  # 듣고 있는 포트 하나 (열림 검사용)
opened.bind(("127.0.0.1", 0))
opened.listen()
open_port = opened.getsockname()[1]
with socket.socket() as s:                # 아무도 듣지 않는 포트 (닫힘 검사용)
    s.bind(("127.0.0.1", 0))
    closed_port = s.getsockname()[1]

mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_health", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
has = mod is not None and all(hasattr(mod, n) for n in ("parse_addr", "check_port", "report"))
checks = [("my_health.py에 parse_addr, check_port, report가 있음", has)]


def safe(f, *a):
    try:
        return f(*a)
    except Exception as e:
        return f"예외 {type(e).__name__}"


if has:
    checks += [
        ("http://localhost:11434/api/version -> ('localhost', 11434)",
         safe(mod.parse_addr, "http://localhost:11434/api/version") == ("localhost", 11434)),
        ("127.0.0.1:8000 -> ('127.0.0.1', 8000)", safe(mod.parse_addr, "127.0.0.1:8000") == ("127.0.0.1", 8000)),
        ("포트가 없으면 http 80, https 443", safe(mod.parse_addr, "http://example.com") == ("example.com", 80)
         and safe(mod.parse_addr, "https://example.com") == ("example.com", 443)),
        ("열린 포트 -> True", safe(mod.check_port, "127.0.0.1", open_port) is True),
        ("닫힌 포트 -> False (예외 없이)", safe(mod.check_port, "127.0.0.1", closed_port) is False),
        ("report는 같은 순서로 '이름 OK/FAIL'", safe(mod.report, {"열림": f"127.0.0.1:{open_port}",
                                                         "닫힘": f"http://127.0.0.1:{closed_port}/health"})
         == ["열림 OK", "닫힘 FAIL"]),
    ]
opened.close()
for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) and has else "아직: X 표시된 항목을 확인하세요")
