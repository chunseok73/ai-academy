# 48권 · 10 실습 70 해답: 목표 좌표 점검기
# 사용: py my_goal_check.py 지도.yaml x1 y1 [x2 y2 ...]   (map_tools.py가 있는 01_slam 폴더에서 실행하거나 그 폴더를 경로에 둠)
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))
from map_tools import load_map

STATE = {0: "빈 곳", 100: "벽", -1: "모름"}

if len(sys.argv) < 2 or (len(sys.argv) - 2) % 2:
    print("좌표는 x y 짝으로 주세요")
    sys.exit(1)
img, state, info = load_map(sys.argv[1])
h, w = state.shape
ox, oy, res = info["origin"][0], info["origin"][1], info["resolution"]
print(f"지도 {w}×{h}칸 = {w * res:.2f}×{h * res:.2f} m")
nums = [float(a) for a in sys.argv[2:]]
points = list(zip(nums[0::2], nums[1::2]))
free = 0
for x, y in points:
    col = int(math.floor((x - ox) / res))
    row = h - 1 - int(math.floor((y - oy) / res))
    if 0 <= row < h and 0 <= col < w:
        s = STATE[int(state[row, col])]
        free += s == "빈 곳"
        print(f"({x:.3f}, {y:.3f}) -> 칸 ({row}, {col}) {s}")
    else:
        print(f"({x:.3f}, {y:.3f}) -> 칸 - 지도 밖")
print(f"빈 곳 {free}/{len(points)}")
