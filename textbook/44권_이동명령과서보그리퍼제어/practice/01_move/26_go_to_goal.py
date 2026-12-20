# 44권 · 10 실습 26 좌표 목록의 곳을 차례로 다녀오기, 간 길을 그림으로
import csv

import matplotlib.pyplot as plt

from goals import GOALS
from ros_lib import HERE, show

ORDER = ["red cube", "red box", "blue cube", "origin"]
show(["python3 go_to_goal.py " + " ".join(f'"{n}"' for n in ORDER)], bg=["ros2 run turtlesim turtlesim_node"])

plt.rcParams["font.family"] = "Malgun Gothic"
with open(HERE / "_out" / "goal_path.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
fig, ax = plt.subplots(figsize=(5.2, 5.0))
ax.plot([float(r["x"]) for r in rows], [float(r["y"]) for r in rows], color="#1F4E79", label="간 길")
for name, (x, y, _, _, yaw) in GOALS.items():
    ax.plot(x, y, "o", color="crimson" if name != "origin" else "green")
    ax.annotate(f"{name}\n{yaw:.0f}도", (x, y), textcoords="offset points", xytext=(6, 6), fontsize=9)
ax.set_xlim(2, 10)
ax.set_ylim(4, 10.5)
ax.set_aspect("equal")
ax.grid(alpha=0.3)
ax.set_title("go_to_goal: 남은 거리와 방향을 보며 이동")
ax.legend(loc="lower right")
fig.tight_layout()
plt.show()
