# 49권 · 10 실습 77 확인. 사용: py 77_fill_check.py [파일.py]
import importlib.util
import sys
from pathlib import Path

target = Path(sys.argv[1] if len(sys.argv) > 1 else "77_fill_nav.py").resolve()
print("확인할 파일:", target.name)
left = target.read_text(encoding="utf-8").count("____")
if left:
    print(f"✘ 아직 빈칸(____)이 {left}곳 남아 있습니다. 채운 뒤 다시 확인하세요.")
    sys.exit(1)
spec = importlib.util.spec_from_file_location("fill", target)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
checks = [
    ("yaw_to_zw(2.8) = (0.0244, 0.9997) (수업 11/27 red cube)", lambda: m.yaw_to_zw(2.8) == (0.0244, 0.9997)),
    ("yaw_to_zw(-90) = (-0.7071, 0.7071)", lambda: m.yaw_to_zw(-90) == (-0.7071, 0.7071)),
    ("zw_to_yaw(0.852, 0.523) = 116.9 (수업 11/30 green cube)", lambda: m.zw_to_yaw(0.852, 0.523) == 116.9),
    ('record("red box", 0.875, 2.658, 53.427) = 수업 11/27 예',
     lambda: m.record("red box", 0.875, 2.658, 53.427) == '"red box": [0.875, 2.658, 0.0, 0.0, 53.4],'),
    ("angle_diff(179, -179) = -2, angle_diff(10, 350) = 20", lambda: (m.angle_diff(179, -179), m.angle_diff(10, 350)) == (-2, 20)),
    ("close_enough: 3 cm 4도 OK, 6 cm 안 됨, -178도와 179도 OK",
     lambda: (m.close_enough([1.2, 0.025, 0, 0, 2.8], [1.23, 0.025, 6.8]), m.close_enough([1.2, 0.025, 0, 0, 2.8], [1.26, 0.025, 2.8]),
              m.close_enough([0, 0, 0, 0, -178], [0.01, 0, 179])) == (True, False, True)),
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
