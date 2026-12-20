# 44권 · 10 실습 33 확인: 연습용 팔과 여러분의 my_arm_guard.py를 켜고, 요청 네 개를 보낸 뒤 팔이 받은 명령을 검사
# 사용: py 33_make_it_check.py [파일.py]
import re
import sys
from pathlib import Path

from ros_lib import run, to_linux

target = Path(sys.argv[1] if len(sys.argv) > 1 else "my_arm_guard.py").resolve()
print("확인할 파일:", target.name)
if not target.exists():
    print("✘ 파일이 없습니다. README.md를 보고 my_arm_guard.py를 먼저 만드세요.")
    sys.exit(1)

REQ = "ros2 topic pub --once -w 1 /study_arm/request study_servo_msgs/msg/ServosPosition"
requests = [
    "{duration: 1.0, position: [{id: 1, position: 600}]}",                          # 그대로 통과
    "{duration: 1.0, position: [{id: 1, position: 900}, {id: 10, position: 100}]}",  # 범위 밖 두 개
    "{duration: 0.1, position: [{id: 10, position: 400}]}",                         # 너무 짧음
    "{duration: 1.0, position: [{id: 7, position: 500}]}",                          # 없는 번호만
]
cmds = []
for r in requests:
    cmds += [f'{REQ} "{r}" > /dev/null', "sleep 1.5"]
out = run(cmds, bg=["python3 fake_arm.py", f"python3 '{to_linux(target)}'"], wait=3.0, bg_log=True, echo=False)
arm, _, guard = out.partition("--- (터미널 3)의 화면 ---")
print("--- 여러분의 노드가 출력한 것 ---")
print(guard.strip() or "(출력 없음)")
got = re.findall(r"명령 받음 id(\d+) \d+→(\d+) \(([\d.]+)초\)", arm)
print("--- 팔이 받은 명령 ---")
for sid, pos, dur in got:
    print(f"id{sid} → {pos} ({dur}초)")
print("---")
want = [("1", "600", "1.00"), ("1", "800", "1.00"), ("10", "200", "1.00"), ("10", "400", "0.50")]
lines = [ln for ln in guard.splitlines() if ln.strip()]
checks = [
    ("팔이 받은 명령이 순서대로 1→600, 1→800, 10→200, 10→400", [(s, p) for s, p, _ in got] == [(s, p) for s, p, _ in want]),
    ("duration: 1.0초는 그대로, 0.1초는 0.5초로", [d for _, _, d in got] == [d for _, _, d in want]),
    ("없는 번호 7은 팔에 가지 않음", "없는 서보 번호" not in arm),
    ("팔이 범위를 고친 일이 없음 (가드가 먼저 고침)", "범위 밖" not in arm and "너무 빠름" not in arm),
    ("요청마다 통과/고침/막음 한 줄", [ln.split(":")[0].strip()[-2:] for ln in lines] == ["통과", "고침", "고침", "막음"]),
]
for text, ok in checks:
    print(("✔ " if ok else "✘ ") + text)
passed = sum(ok for _, ok in checks)
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
