# 45권 · 10 실습 44 확인: 빔 360개, angle_min -π인 스캔(연습용 라이다와 같은 모양)으로 검사
# 사용: py 44_fill_check.py [파일.py]
import importlib.util
import math
import sys
from pathlib import Path

target = Path(sys.argv[1] if len(sys.argv) > 1 else "44_fill_scan.py").resolve()
print("확인할 파일:", target.name)
left = target.read_text(encoding="utf-8").count("____")
if left:
    print(f"✘ 아직 빈칸(____)이 {left}곳 남아 있습니다. 채운 뒤 다시 확인하세요.")
    sys.exit(1)
spec = importlib.util.spec_from_file_location("fill", target)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

N, A0, INC = 360, -math.pi, 2 * math.pi / 360
ranges = [3.0] * N
ranges[180] = 1.5      # 앞 0도
ranges[185] = 0.9      # 앞 5도
ranges[175] = 0.0      # 앞 -5도: 못 잰 값
ranges[178] = math.inf
ranges[270] = 0.6      # 왼쪽 90도
checks = [
    ("angle_of(270) = π/2 (왼쪽)", lambda: abs(m.angle_of(270, A0, INC) - math.pi / 2) < 1e-9),
    ("index_of: 앞 0도 180, 왼쪽 90도 270, 오른쪽 -90도 90, 뒤 180도 0",
     lambda: [m.index_of(d, A0, INC, N) for d in (0, 90, -90, 180)] == [180, 270, 90, 0]),
    ("valid: 1.5 O, 0.0 X, inf X, 12.0(=range_max) X",
     lambda: [m.valid(r, 0.12, 12.0) for r in (1.5, 0.0, math.inf, 12.0)] == [True, False, False, False]),
    ("sector_min 앞 ±10도 = 0.9 (0.0과 inf는 빼고)", lambda: m.sector_min(ranges, 0, 10, A0, INC, 0.12, 12.0) == 0.9),
    ("sector_min 모두 못 잰 값이면 inf", lambda: m.sector_min([0.0] * N, 0, 10, A0, INC, 0.12, 12.0) == math.inf),
    ("to_xy(2, π/2) = (0, 2) 왼쪽 2 m", lambda: all(abs(a - b) < 1e-9 for a, b in zip(m.to_xy(2, math.pi / 2), (0, 2)))),
]
passed = 0
for text, test in checks:
    try:
        ok = bool(test())
    except Exception as e:
        ok, text = False, f"{text}  ({type(e).__name__}: {e})"
    passed += ok
    print(("✔ " if ok else "✘ ") + text)
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
