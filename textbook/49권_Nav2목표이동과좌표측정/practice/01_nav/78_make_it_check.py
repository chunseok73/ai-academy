# 49권 · 10 실습 78 확인: 연습용 Nav2를 켜고 여러분의 my_patrol.py를 실행해 출력과 로봇이 간 곳을 검사
# 사용: py 78_make_it_check.py [파일.py]
import csv
import json
import math
import sys
from pathlib import Path

from ros_lib import HERE, run, to_linux

target = Path(sys.argv[1] if len(sys.argv) > 1 else "my_patrol.py").resolve()
print("확인할 파일:", target.name)
if not target.exists():
    print("✘ 파일이 없습니다. README.md를 보고 my_patrol.py를 먼저 만드세요.")
    sys.exit(1)
POS = {"origin": [0.0, 0.0, 0.0, 0.0, 0.0], "spot A": [0.25, -0.7, 0.0, 0.0, 0.0], "spot B": [-1.1, -1.2, 0.0, 0.0, 180.0],
       "in box": [0.65, -0.7, 0.0, 0.0, 0.0]}
(HERE / "_out").mkdir(exist_ok=True)
pfile = HERE / "_out" / "check_positions.json"
pfile.write_text(json.dumps(POS), encoding="utf-8")
(HERE / "_out" / "robot_path.csv").unlink(missing_ok=True)
INIT = ('ros2 topic pub -t 3 /initialpose geometry_msgs/msg/PoseWithCovarianceStamped '
        '"{header: {frame_id: map}, pose: {pose: {position: {x: 0.0, y: 0.0}, orientation: {z: 0.0, w: 1.0}}}}" > /dev/null')
names = ["spot A", "in box", "nowhere", "spot B", "origin"]
cmd = f"python3 '{to_linux(target)}' '{to_linux(pfile)}' " + " ".join(f"'{n}'" for n in names)
out = run([INIT, cmd], bg=["ros2 launch navigation.launch.py"], wait=6.0, echo=False, timeout=300)
print("--- 여러분의 노드가 출력한 것 ---")
print(out.strip() or "(출력 없음)")
lines = [ln.strip() for ln in out.splitlines() if ln.strip()]
want = ["도착: spot A", "실패: in box", "없음: nowhere", "도착: spot B", "도착: origin", "완료 3/5"]
path = []
if (HERE / "_out" / "robot_path.csv").exists():
    with open(HERE / "_out" / "robot_path.csv", encoding="utf-8") as f:
        path = [(float(r["x"]), float(r["y"])) for r in csv.DictReader(f)]
near = {n: min((math.dist(p, POS[n][:2]) for p in path), default=9) for n in ("spot A", "spot B")}
checks = [
    ("목표마다 한 줄, 순서대로 (도착, 실패, 없음)", [ln for ln in lines if ln.split(":")[0] in ("도착", "실패", "없음")] == want[:-1]),
    ("마지막 줄 '완료 3/5'", bool(lines) and lines[-1] == "완료 3/5"),
    ("로봇이 spot A, spot B에 실제로 감 (5 cm 안)", all(d < 0.05 for d in near.values())),
]
print("---")
for text, ok in checks:
    print(("✔ " if ok else "✘ ") + text)
passed = sum(ok for _, ok in checks)
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
