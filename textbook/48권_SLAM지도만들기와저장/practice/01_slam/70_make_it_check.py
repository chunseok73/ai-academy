# 48권 · 10 실습 70 확인: 여러분의 my_goal_check.py를 수업 지도 두 개와 여러 좌표로 실행해 비교
# 사용: py 70_make_it_check.py [파일.py]
import math
import subprocess
import sys
from pathlib import Path

from map_tools import HERE, load_map

target = Path(sys.argv[1] if len(sys.argv) > 1 else "my_goal_check.py").resolve()
print("확인할 파일:", target.name)
if not target.exists():
    print("✘ 파일이 없습니다. README.md를 보고 my_goal_check.py를 먼저 만드세요.")
    sys.exit(1)
STATE = {0: "빈 곳", 100: "벽", -1: "모름"}


def expected(yaml_path, nums):
    img, state, info = load_map(yaml_path)
    h, w = state.shape
    ox, oy, res = info["origin"][0], info["origin"][1], info["resolution"]
    lines = [f"지도 {w}×{h}칸 = {w * res:.2f}×{h * res:.2f} m"]
    free = 0
    pts = list(zip(nums[0::2], nums[1::2]))
    for x, y in pts:
        col = int(math.floor((x - ox) / res))
        row = h - 1 - int(math.floor((y - oy) / res))
        if 0 <= row < h and 0 <= col < w:
            s = STATE[int(state[row, col])]
            lines.append(f"({x:.3f}, {y:.3f}) -> 칸 ({row}, {col}) {s}")
            free += s == "빈 곳"
        else:
            lines.append(f"({x:.3f}, {y:.3f}) -> 칸 - 지도 밖")
    lines.append(f"빈 곳 {free}/{len(pts)}")
    return lines


CASES = [
    ("수업 1팀 지도와 수업 좌표 4개, 지도 밖 1개, 벽 1개", HERE / "course" / "team1_map.yaml",
     ["0.120", "0.008", "0.617", "0.333", "1.808", "0.420", "2.038", "-0.261", "9", "0", "-1.3", "1.82"]),
    ("손질한 지도: 출발점, 상자 안, 경기장 밖 회색", HERE / "course" / "edited_map.yaml",
     ["0", "0", "0.6", "0.8", "-1.8", "0.5"]),
]
passed = 0
for title, yaml_path, args in CASES:
    r = subprocess.run([sys.executable, str(target), str(yaml_path), *args], capture_output=True, text=True,
                       encoding="utf-8", errors="replace", cwd=HERE, timeout=60)
    got = [ln.strip() for ln in r.stdout.splitlines() if ln.strip()]
    want = expected(yaml_path, [float(a) for a in args])
    ok = got == want
    passed += ok
    print(("✔ " if ok else "✘ ") + title)
    for ln in want:
        print(("   " if ln in got else " ✘ ") + ln)
    if not ok:
        print("   --- 여러분의 출력 ---")
        print("   " + ("\n   ".join(got) if got else "(출력 없음) " + r.stderr.strip()[-200:]))
r = subprocess.run([sys.executable, str(target), str(CASES[0][1]), "1.0"], capture_output=True, text=True,
                   encoding="utf-8", errors="replace", cwd=HERE, timeout=60)
ok = "좌표는 x y 짝으로 주세요" in r.stdout
passed += ok
print(("✔ " if ok else "✘ ") + "좌표가 하나뿐이면 '좌표는 x y 짝으로 주세요'")
print(f"결과: {passed}/3", "통과" if passed == 3 else "다시 확인")
