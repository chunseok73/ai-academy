# 51권 · 10 실습 96 확인. 사용: py 96_fill_check.py [파일.py]
import importlib.util
import sys
from pathlib import Path

from color_lib import LAB_RANGES, make_scene

target = Path(sys.argv[1] if len(sys.argv) > 1 else "96_fill_color.py").resolve()
print("확인할 파일:", target.name)
left = target.read_text(encoding="utf-8").count("____")
if left:
    print(f"✘ 아직 빈칸(____)이 {left}곳 남아 있습니다. 채운 뒤 다시 확인하세요.")
    sys.exit(1)
spec = importlib.util.spec_from_file_location("fill", target)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
scene, left_scene = make_scene(), make_scene(red_x=200)
checks = [
    ("find_color: 빨간 큐브 가운데 (320, 240)", lambda: m.find_color(scene, *LAB_RANGES["red"]) == (320, 240)),
    ("find_color: 빨간 큐브가 왼쪽이면 (200, 240)", lambda: m.find_color(left_scene, *LAB_RANGES["red"]) == (200, 240)),
    ("find_color: 초록 큐브 (525, 315) 근처", lambda: abs(m.find_color(scene, *LAB_RANGES["green"])[0] - 525) <= 2),
    ("find_color: 없는 색 범위면 None", lambda: m.find_color(scene, (0, 0, 0), (10, 10, 10)) is None),
    ("box_to_pixel: 0~1 비율 [0.25, 0.5, 0.75, 1.0] -> [160, 240, 480, 480]",
     lambda: m.box_to_pixel([0.25, 0.5, 0.75, 1.0], 640, 480) == [160, 240, 480, 480]),
    ("box_to_pixel: 픽셀 [285.4, 205, 355, 275.6] -> [285, 205, 355, 276]",
     lambda: m.box_to_pixel([285.4, 205, 355, 275.6], 640, 480) == [285, 205, 355, 276]),
    ("move((200, 240)) = (-0.096, 0.0), move((320, 300)) = (0.0, 0.048)",
     lambda: (m.move((200, 240)), m.move((320, 300))) == ((-0.096, 0.0), (0.0, 0.048))),
]
passed = 0
for name, f in checks:
    try:
        ok = bool(f())
    except Exception as e:
        ok, name = False, f"{name}  [{type(e).__name__}: {e}]"
    passed += ok
    print("✔" if ok else "✘", name)
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
