# 43권 · 10 실습 16 파이썬 발행 노드로 정사각형 그리기, 거북이가 간 길을 그림으로
import csv

import matplotlib.pyplot as plt

from ros_lib import HERE, show

show([
    "python3 square_pub.py slide",
    "ros2 service call /reset std_srvs/srv/Empty",
    "python3 square_pub.py turn",
], bg=["ros2 run turtlesim turtlesim_node"])

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, axes = plt.subplots(1, 2, figsize=(9, 4.4))
for ax, mode, title in zip(axes, ["slide", "turn"], ["slide: 옆으로 미끄러지기 (linear.y)", "turn: 직진 + 90도 회전"]):
    with open(HERE / "_out" / f"square_{mode}.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    xs = [float(r["x"]) for r in rows]
    ys = [float(r["y"]) for r in rows]
    ax.plot(xs, ys, color="#1F4E79")
    ax.plot(xs[0], ys[0], "o", color="green", label="시작")
    ax.plot(xs[-1], ys[-1], "s", color="crimson", label="끝")
    ax.set_title(title)
    ax.set_xlim(4.5, 8.5)
    ax.set_ylim(4.5, 8.5)
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper right")
fig.suptitle("/turtle1/pose 로 받은 거북이 위치 (turtlesim 칸 단위)")
fig.tight_layout()
plt.show()
