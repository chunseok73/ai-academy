# 44권 · 10 실습 32 확인: 수업 11/27, 12/01 기록의 값과 같은지 봄
# 사용: py 32_fill_check.py [파일.py]
import importlib.util
import sys
from pathlib import Path

target = Path(sys.argv[1] if len(sys.argv) > 1 else "32_fill_quat.py").resolve()
print("확인할 파일:", target.name)
left = target.read_text(encoding="utf-8").count("____")
if left:
    print(f"✘ 아직 빈칸(____)이 {left}곳 남아 있습니다. 채운 뒤 다시 확인하세요.")
    sys.exit(1)
spec = importlib.util.spec_from_file_location("fill", target)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

COURSE = ('ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "{pose: {header: {frame_id: map}, '
          'pose: {position: {x: 1.2, y: 0.025}, orientation: {z: 0.0244, w: 0.9997}}}}" --feedback')
checks = [
    ("yaw 2.8도 -> (0.0244, 0.9997)  수업 red cube", lambda: m.yaw_to_quat(2.8) == (0.0244, 0.9997)),
    ("yaw 0도 -> (0.0, 1.0)  수업 origin", lambda: m.yaw_to_quat(0) == (0.0, 1.0)),
    ("(0.998, 0.061) -> 173.0도  수업 green cube", lambda: m.quat_to_yaw(0.998, 0.061) == 173.0),
    ("(0.728, 0.685) -> 93.5도  수업 red cube(12/01)", lambda: m.quat_to_yaw(0.728, 0.685) == 93.5),
    ("goal_cmd가 수업 11/27 red cube 명령과 똑같음", lambda: m.goal_cmd(1.2, 0.025, 2.8) == COURSE),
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
