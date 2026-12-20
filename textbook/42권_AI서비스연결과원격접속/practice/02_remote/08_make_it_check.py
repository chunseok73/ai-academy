# 42권 · 10 실습 8 확인: python 08_make_it_check.py [파일]
import importlib.util
import socket
import sys
import time
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).parent / "my_port_check.py")
if not path.exists():
    sys.exit(f"파일이 없습니다: {path.name} (만들고 다시 실행하세요)")
spec = importlib.util.spec_from_file_location("my_port_check", path)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

ok = ng = 0


def check(label, got, want):
    global ok, ng
    same = got == want
    ok, ng = (ok + 1, ng) if same else (ok, ng + 1)
    print("O" if same else "X", label, "" if same else f"(나온 값 {got!r}, 맞는 값 {want!r})")


def attempt(fn):
    try:
        return fn()
    except Exception as e:
        return f"오류 {type(e).__name__}"


srv = socket.socket()
srv.bind(("127.0.0.1", 0))
srv.listen(10)
open_port = srv.getsockname()[1]
tmp = socket.socket()
tmp.bind(("127.0.0.1", 0))
closed_port = tmp.getsockname()[1]
tmp.close()  # 방금 닫은 포트: 아무도 안 받음

check("check_port, check_robot 함수가 있음", [callable(getattr(m, n, None)) for n in ("check_port", "check_robot")], [True, True])
check("열린 포트는 열림", attempt(lambda: m.check_port("127.0.0.1", open_port)), "열림")
check("닫힌 포트는 닫힘", attempt(lambda: m.check_port("127.0.0.1", closed_port, timeout=3.0)), "닫힘")
t0 = time.time()
got = attempt(lambda: m.check_port("192.0.2.1", 22, timeout=0.5))
check("닿지 않는 주소는 시간 초과", got, "시간 초과")
check("timeout을 지킴(0.5초를 주면 2초 안에 끝남)", time.time() - t0 < 2, True)
check("check_robot 이름별 결과",
      attempt(lambda: m.check_robot("127.0.0.1", {"연습": open_port, "없음": closed_port}, timeout=3.0)), {"연습": "열림", "없음": "닫힘"})
check("check_robot 기본 포트 이름", attempt(lambda: sorted(m.check_robot("127.0.0.1", timeout=0.5))), ["SSH", "VNC"])
srv.close()
print(f"성공: {ok}개 모두 통과" if ng == 0 else f"{ng}개를 고치세요 (통과 {ok}개)")
