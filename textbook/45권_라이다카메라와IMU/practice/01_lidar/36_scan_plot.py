# 45권 · 10 실습 36 스캔을 그림으로: 라이다가 본 모양(극좌표)과 지도 위에 겹치기
import csv
import math

import matplotlib.pyplot as plt

from map_tools import extent, load_map
from ros_lib import HERE, show

show(["python3 scan_to_csv.py"], bg=["python3 fake_lidar.py --ros-args -p x:=0.0 -p y:=0.0 -p yaw:=30.0"])

with open(HERE / "_out" / "scan.csv", encoding="utf-8") as f:
    rows = list(csv.reader(f))
rx, ry, ryaw = map(float, rows[1])
beams = [(float(a), float(r)) for _, a, r in rows[3:]]
RANGE_MIN, RANGE_MAX = 0.12, 12.0
ok = [(a, r) for a, r in beams if RANGE_MIN < r < RANGE_MAX]

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig = plt.figure(figsize=(10.5, 4.8))
ax1 = fig.add_subplot(1, 2, 1, projection="polar")
ax1.set_theta_zero_location("N")                     # 로봇 앞(0도)을 위로, 왼쪽(+90도)이 왼쪽에
ax1.scatter([a for a, _ in ok], [r for _, r in ok], s=4, color="#1F4E79")
ax1.set_rmax(2.0)
ax1.set_title("라이다가 본 모양 (로봇 기준, 위가 앞)", fontsize=10)

img, _, res, ox, oy = load_map()
ax2 = fig.add_subplot(1, 2, 2)
ax2.imshow(img, cmap="gray", extent=extent(img, res, ox, oy))
xs = [rx + r * math.cos(ryaw + a) for a, r in ok]     # 로봇 기준 (r, 각도) -> 지도 좌표
ys = [ry + r * math.sin(ryaw + a) for a, r in ok]
ax2.scatter(xs, ys, s=4, color="crimson", label="스캔 점")
ax2.arrow(rx, ry, 0.3 * math.cos(ryaw), 0.3 * math.sin(ryaw), width=0.03, color="green", label="로봇과 앞 방향")
ax2.set_xlim(-1.7, 1.6)
ax2.set_ylim(-1.8, 1.9)
ax2.set_title("수업 지도 map_01 위에 겹친 스캔 (m)", fontsize=10)
ax2.legend(loc="lower right", fontsize=8)
fig.tight_layout()
plt.show()
