# 47권 · 10 실습 60 확인. 사용: py 60_fill_check.py [파일.py]
import importlib.util
import sys
from pathlib import Path

target = Path(sys.argv[1] if len(sys.argv) > 1 else "60_fill_board.py").resolve()
print("확인할 파일:", target.name)
left = target.read_text(encoding="utf-8").count("____")
if left:
    print(f"✘ 아직 빈칸(____)이 {left}곳 남아 있습니다. 채운 뒤 다시 확인하세요.")
    sys.exit(1)
spec = importlib.util.spec_from_file_location("fill", target)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
RED = ('ros2 topic pub --once /study_board/set_rgb study_board_msgs/msg/RGBStates "{states: [{index: 1, red: 255, '
       'green: 0, blue: 0}, {index: 2, red: 255, green: 0, blue: 0}]}"')
checks = [
    ("mv_to_v(8431) = 8.431 (수업 배터리 값)", lambda: m.mv_to_v(8431) == 8.431),
    ("percent: 8.431 V -> 100, 7.4 V -> 50, 6.0 V -> 0", lambda: [m.percent(v) for v in (8.431, 7.4, 6.0)] == [100, 50, 0]),
    ("color_for: 7.8 초록, 7.3 노랑, 7.0 노랑, 6.9 빨강",
     lambda: [m.color_for(v) for v in (7.8, 7.3, 7.0, 6.9)] == [(0, 255, 0), (255, 255, 0), (255, 255, 0), (255, 0, 0)]),
    ("beep_total(0.1, 0.1, 3) = 0.6 (수업 '삐삐삐')", lambda: m.beep_total(0.1, 0.1, 3) == 0.6),
    ("rgb_cmd(255, 0, 0)이 수업 빨강 명령과 같은 모양", lambda: m.rgb_cmd(255, 0, 0) == RED),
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
