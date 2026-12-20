# 48권 · 10 실습 69 확인. 사용: py 69_fill_check.py [파일.py]
import importlib.util
import sys
from pathlib import Path

target = Path(sys.argv[1] if len(sys.argv) > 1 else "69_fill_map.py").resolve()
print("확인할 파일:", target.name)
left = target.read_text(encoding="utf-8").count("____")
if left:
    print(f"✘ 아직 빈칸(____)이 {left}곳 남아 있습니다. 채운 뒤 다시 확인하세요.")
    sys.exit(1)
spec = importlib.util.spec_from_file_location("fill", target)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
O1 = (-4.32, -2.41)                      # 수업 1팀 지도: 152×159칸, 0.05 m
checks = [
    ("map_size(152, 159, 0.05) = (7.6, 7.95)", lambda: m.map_size(152, 159, 0.05) == (7.6, 7.95)),
    ("world_to_cell(0, 0, 1팀) = (110, 86) (로봇을 켠 자리)", lambda: m.world_to_cell(0, 0, O1, 0.05, 159) == (110, 86)),
    ("world_to_cell(1.808, 0.420, 1팀) = (102, 122) (수업 Red)", lambda: m.world_to_cell(1.808, 0.420, O1, 0.05, 159) == (102, 122)),
    ("cell_to_world(158, 0, 1팀) = (-4.295, -2.385) (그림 왼쪽 아래 칸)", lambda: m.cell_to_world(158, 0, O1, 0.05, 159) == (-4.295, -2.385)),
    ("cell_state: 0 벽, 254 빈 곳", lambda: [m.cell_state(v) for v in (0, 254)] == ["벽", "빈 곳"]),
    ("cell_state(205)는 빈 곳(free_thresh 0.25, 이 PC의 map_server와 같음), free_thresh 0.19이면 모름",
     lambda: [m.cell_state(205), m.cell_state(205, free_thresh=0.19)] == ["빈 곳", "모름"]),
    ("cell_state(100) = 모름, cell_state(220) = 빈 곳 (경계 값)", lambda: [m.cell_state(v) for v in (100, 220)] == ["모름", "빈 곳"]),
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
