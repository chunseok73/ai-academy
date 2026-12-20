# 49권 · 10 실습 75 차례로 돌기: origin -> red cube -> blue box -> green cube -> origin, 지나간 길을 그림 (10 실습 73을 먼저 실행)
import csv
import json
import math

import matplotlib.pyplot as plt

from map_tools import HERE, extent, load_map
from ros_lib import show

show(['ros2 topic pub -t 3 /initialpose geometry_msgs/msg/PoseWithCovarianceStamped "{header: {frame_id: map}, pose: {pose: {position: {x: 0.0, y: 0.0}, orientation: {z: 0.0, w: 1.0}}}}" > /dev/null',
      "python3 nav_tour.py 'red cube' 'blue box' 'green cube' origin"],
     bg=["ros2 launch navigation.launch.py"], wait=6.0)

img, state, info = load_map(HERE / "map" / "map_01.yaml")
with open(HERE / "_out" / "robot_path.csv", encoding="utf-8") as f:
    path = list(csv.DictReader(f))
pos = json.loads((HERE / "_out" / "positions.json").read_text(encoding="utf-8"))
pos["blue box"] = [0.57, 0.2, 0.0, 0.0, 90.0]
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, ax = plt.subplots(figsize=(6, 6.4))
ax.imshow(img, cmap="gray", extent=extent(img, info), vmin=0, vmax=255)
ax.plot([float(p["x"]) for p in path], [float(p["y"]) for p in path], color="#1F4E79", lw=1.5, label="로봇이 지나간 길")
for name, r in pos.items():
    a = math.radians(r[4])
    ax.arrow(r[0], r[1], 0.15 * math.cos(a), 0.15 * math.sin(a), width=0.02, color="crimson")
    ax.annotate(name, (r[0], r[1]), xytext=(5, -12), textcoords="offset points", fontsize=8, color="crimson")
ax.set_xlim(-1.6, 1.5)
ax.set_ylim(-1.75, 1.75)
ax.set_xlabel("x (m)")
ax.set_ylabel("y (m)")
ax.set_title("목표 좌표(빨간 화살표)와 지나간 길", fontsize=10)
ax.legend(fontsize=8, loc="lower left")
fig.tight_layout()
plt.show()
