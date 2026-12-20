# 45권 · 10 실습 38 두 곳에서 출발해 벽과 상자 앞에서 서기, 간 길을 지도 위에
import csv

import matplotlib.pyplot as plt

from map_tools import extent, load_map
from ros_lib import HERE, show

STARTS = {"wall": (0.0, 0.0, 0.0), "box": (0.65, -0.25, 90.0)}     # 이름: (x, y, 방향 도)
for name, (x, y, yaw) in STARTS.items():
    show([f"python3 wall_stop.py {name}"],
         bg=[f"python3 fake_lidar.py --ros-args -p x:={x} -p y:={y} -p yaw:={yaw}"])

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
img, _, res, ox, oy = load_map()
fig, ax = plt.subplots(figsize=(5.2, 5.4))
ax.imshow(img, cmap="gray", extent=extent(img, res, ox, oy))
for name, color in [("wall", "#1F4E79"), ("box", "crimson")]:
    with open(HERE / "_out" / f"stop_{name}.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    xs, ys = [float(r["x"]) for r in rows], [float(r["y"]) for r in rows]
    ax.plot(xs, ys, color=color, lw=2, label=f"{name} 출발 → 멈춤")
    ax.plot(xs[0], ys[0], "o", color=color)
    ax.add_patch(plt.Circle((xs[-1], ys[-1]), 0.13, fill=False, color=color))   # 멈춘 자리의 로봇 크기
ax.set_xlim(-1.7, 1.6)
ax.set_ylim(-1.8, 1.9)
ax.set_title("앞 거리 0.35 m에서 멈춤 (원 = 로봇 반지름 0.13 m)", fontsize=10)
ax.legend(loc="lower left", fontsize=8)
fig.tight_layout()
plt.show()
