# 44권 · 10 실습 24 수업 11/26 음성 명령 시험의 속도 벡터를 실행하고 길을 그림으로
import csv

import matplotlib.pyplot as plt

from ros_lib import HERE, show

PLANS = {
    "forward_turn": ("앞으로 1미터 가서 뒤돌아", "[[0.2, 0, 0, 5], [0, 0, 1.0, 3.14]]"),
    "square": ("한 변이 50센티인 사각형을 그려", "[" + ", ".join(["[0.2, 0, 0, 2.5], [0, 0, 1.0, 1.57]"] * 4) + "]"),
    "too_fast": ("속도 5로 앞으로 가", "[[5.0, 0, 0, 2]]"),
}
RESET = "ros2 service call /reset std_srvs/srv/Empty > /dev/null"
cmds = []
for key, (_, plan) in PLANS.items():
    cmds += [RESET, f"python3 run_vectors.py {key} '{plan}'"]
show(cmds, bg=["ros2 run turtlesim turtlesim_node"])

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, axes = plt.subplots(1, 3, figsize=(10.5, 3.8))
for ax, (key, (title, _)) in zip(axes, PLANS.items()):
    with open(HERE / "_out" / f"{key}.csv", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    xs = [float(r["x"]) for r in rows]
    ys = [float(r["y"]) for r in rows]
    ax.plot(xs, ys, color="#1F4E79")
    ax.plot(xs[0], ys[0], "o", color="green", label="시작")
    ax.plot(xs[-1], ys[-1], "s", color="crimson", label="끝")
    ax.set_title(title, fontsize=10)
    ax.set_xlim(5.0, 8.0)
    ax.set_ylim(4.8, 7.8)
    ax.set_aspect("equal")
    ax.grid(alpha=0.3)
    ax.legend(loc="upper right", fontsize=8)
fig.suptitle("속도 벡터 목록대로 움직인 거북이의 길 (1칸 = 1 m로 생각)")
fig.tight_layout()
plt.show()
