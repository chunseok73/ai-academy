# 52권 · 10 실습 105 확인. 사용: py 105_fill_check.py [파일.py]
import importlib.util
import sys
from pathlib import Path

target = Path(sys.argv[1] if len(sys.argv) > 1 else "105_fill_transport.py").resolve()
print("확인할 파일:", target.name)
left = target.read_text(encoding="utf-8").count("____")
if left:
    print(f"✘ 아직 빈칸(____)이 {left}곳 남아 있습니다. 채운 뒤 다시 확인하세요.")
    sys.exit(1)
spec = importlib.util.spec_from_file_location("fill", target)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
checks = [
    ("yaw_to_zw(93.5) = (0.7284, 0.6852) (수업 12/01 red cube의 z 0.728, w 0.685)", lambda: m.yaw_to_zw(93.5) == (0.7284, 0.6852)),
    ("speed(140) = 0.1 (잘림), speed(50) = 0.04, speed(-200) = -0.1",
     lambda: (m.speed(140), round(m.speed(50), 4), m.speed(-200)) == (0.1, 0.04, -0.1)),
    ("should_stop: 마지막 세 개가 모두 15 안일 때만",
     lambda: (m.should_stop([40, 12, -9, 14]), m.should_stop([12, -9, 20]), m.should_stop([5, 5])) == (True, False, False)),
    ("call_parts(\"pick('red cube')\") = ('pick', 'red cube'), 'pick(x)' = None",
     lambda: (m.call_parts("pick('red cube')"), m.call_parts("pick(x)")) == (("pick", "red cube"), None)),
    ("goal_job: 1, 2, 3번째 = pick, place, pick", lambda: [m.goal_job(n) for n in (1, 2, 3)] == ["pick", "place", "pick"]),
    ("nav_goal_cmd(-0.334, 0.981, 91.3) = 수업 12/02 red box 명령",
     lambda: m.nav_goal_cmd(-0.334, 0.981, 91.3) == 'ros2 topic pub --once /nav_goal geometry_msgs/msg/PoseStamped '
     '"{header: {frame_id: map}, pose: {position: {x: -0.334, y: 0.981}, orientation: {z: 0.7151, w: 0.699}}}"'),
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
