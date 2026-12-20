# 43권 · 10 실습 20 확인: turtlesim을 켜고 여러분의 파일을 실행한 뒤, 거북이가 1칸쯤 가서 멈췄는지 봄
# 사용: py 20_fill_check.py            (이 폴더의 20_fill_stop.py)
#       py 20_fill_check.py 다른파일.py
import re
import sys
from pathlib import Path

from ros_lib import run, to_linux

target = Path(sys.argv[1] if len(sys.argv) > 1 else "20_fill_stop.py").resolve()
print("확인할 파일:", target.name)
left = target.read_text(encoding="utf-8").count("____")
if left:
    print(f"✘ 아직 빈칸(____)이 {left}곳 남아 있습니다. 채운 뒤 다시 확인하세요.")
    sys.exit(1)

out = run([
    "ros2 topic echo /turtle1/pose --once",
    f"python3 '{to_linux(target)}'",
    "ros2 topic echo /turtle1/pose --once",
], bg=["ros2 run turtlesim turtlesim_node"], echo=False)
poses = re.findall(r"x: ([-\d.]+)\ny: ([-\d.]+)\ntheta: ([-\d.]+)\nlinear_velocity: ([-\d.]+)", out)
if len(poses) < 2 or "Traceback" in out:
    print("✘ 실행 중 문제가 생겼습니다:")
    print(out)
    sys.exit(1)
(x0, y0, _, _), (x1, y1, _, v1) = [tuple(map(float, p)) for p in poses]
checks = [
    ("빈칸 없음", True),
    (f"앞으로 {x1 - x0:.2f}칸 움직임 (0.6~1.5칸이면 1초 직진)", 0.6 <= x1 - x0 <= 1.5),
    (f"옆으로는 {abs(y1 - y0):.2f}칸 (0.05 미만)", abs(y1 - y0) < 0.05),
    (f"끝난 직후 속도 {v1:.1f} (0이면 정지 메시지가 갔음)", v1 == 0.0),
]
for text, ok in checks:
    print(("✔ " if ok else "✘ ") + text)
passed = sum(ok for _, ok in checks)
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
