# 45권 · 10 실습 45 확인: 연습용 IMU와 여러분의 my_tilt_alarm.py를 켜고 11초 동안 /study_tilt를 받아 검사
# 사용: py 45_make_it_check.py [파일.py]
import re
import sys
from pathlib import Path

from ros_lib import run, to_linux

target = Path(sys.argv[1] if len(sys.argv) > 1 else "my_tilt_alarm.py").resolve()
print("확인할 파일:", target.name)
if not target.exists():
    print("✘ 파일이 없습니다. README.md를 보고 my_tilt_alarm.py를 먼저 만드세요.")
    sys.exit(1)

out = run(["timeout -s INT 11 ros2 topic echo /study_tilt --field data | grep -v -- '---'"],
          bg=["python3 fake_imu.py", f"python3 '{to_linux(target)}'"], wait=1.5, bg_log=True, echo=False)
values_text, _, rest = out.partition("--- (터미널 2)의 화면 ---")
_, _, mine = rest.partition("--- (터미널 3)의 화면 ---")
values = [float(v) for v in re.findall(r"^-?\d+\.\d+(?:e-?\d+)?$", values_text, re.M)]
lines = [ln.strip() for ln in mine.splitlines() if ln.strip()]
print("--- 여러분의 노드가 출력한 것 ---")
print("\n".join(lines) or "(출력 없음)")
print(f"--- /study_tilt 로 받은 값 {len(values)}개" + (f", 가장 작게 {min(values):.1f}, 가장 크게 {max(values):.1f}" if values else ""))
nums = [float(x) for x in re.findall(r"기울기 (-?\d+\.\d)도", mine)]
heads = [ln.split(":")[0][-2:] for ln in lines]
checks = [
    ("/study_tilt를 1초에 20번 넘게 발행 (11초에 220개 넘게)", len(values) > 220),
    ("/study_tilt 값의 범위가 약 0~20도", bool(values) and min(values) < 2 and 18 < max(values) < 22),
    ("상태가 바뀔 때만 출력: 경고 한 번, 정상 한 번 순서", heads == ["경고", "정상"]),
    ("경고는 15도를 넘은 직후 (15~17도)", len(nums) == 2 and 15 <= nums[0] <= 17),
    ("정상은 10도 아래로 내려간 직후 (8~10도)", len(nums) == 2 and 8 <= nums[1] <= 10),
]
for text, ok in checks:
    print(("✔ " if ok else "✘ ") + text)
passed = sum(ok for _, ok in checks)
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
