# 11 실습 24 확인: 채운 파일의 다섯 함수를 시험   사용: py 24_fill_check.py [파일]
import importlib.util
import sys
from pathlib import Path

from arch_data import HANDOFF_LINKS, HANDOFFS, LATENCY_MS, LINKS

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("24_fill_arch.py"))
try:
    spec = importlib.util.spec_from_file_location("filled", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except SyntaxError as e:
    sys.exit(f"아직 채우지 않은 빈칸이 있습니다 (SyntaxError, {e.lineno}번째 줄 근처)")

# 55권 시나리오의 '누가' 12단계
WHO = ["작업자", "작업자", "로봇", "관제", "DB", "로봇", "관제", "로봇", "로봇", "DB", "로봇", "작업자"]
steps = [(w, "") for w in WHO]
small = [("A", "x", "y", "REST", "", 100, 2), ("B", "y", "z", "ROS topic", "", 50, 10)]

checks = [
    ("55권 시나리오의 주고받기 9곳", lambda: len(m.find_handoffs(steps)) == 9),
    ("첫 주고받기는 2단계 작업자 -> 로봇", lambda: m.find_handoffs(steps)[0] == (2, "작업자", "로봇")),
    ("한 사람만 있으면 주고받기 없음", lambda: m.find_handoffs([("로봇", ""), ("로봇", "")]) == []),
    ("작은 예 초당 700 byte", lambda: m.bytes_per_sec(small) == 700),
    ("교재 예시 합계 10445 byte", lambda: round(m.bytes_per_sec(LINKS)) == 10445),
    ("비상 정지 L13 -> L6 -> L14 = 280 ms", lambda: m.path_ms(["L13", "L6", "L14"], LINKS, LATENCY_MS) == 280),
    ("교재 예시: 연결이 없는 주고받기 없음",
     lambda: m.uncovered([h[0] for h in HANDOFFS], HANDOFF_LINKS, LINKS) == []),
    ("없는 L99를 적으면 그 단계가 나옴", lambda: m.uncovered([2, 3], {2: ["L2"], 3: ["L3", "L99"]}, LINKS) == [3]),
    ("가장 바쁜 연결은 L8", lambda: m.busiest(LINKS) == "L8"),
]
ok = 0
for name, f in checks:
    try:
        good = bool(f())
    except Exception as e:  # 계산 중 오류도 틀린 것으로
        good, name = False, f"{name} ({type(e).__name__})"
    ok += good
    print(("통과 " if good else "다시 ") + name)
print(f"{ok}/{len(checks)} 통과")
