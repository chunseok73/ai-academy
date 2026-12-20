# 10 실습 113 · 운동학 모형(sim_lib)과 물리 시뮬레이터(Gazebo)의 결과를 나란히: 10 실습 112가 남긴 _out/*.csv를 읽음
import csv
from math import radians
from pathlib import Path

import matplotlib.pyplot as plt
from sim_lib import fmt, pub_rt, run

OUT = Path(__file__).resolve().parent / "_out"
STOP = pub_rt((0, 0, 0), 10, 3)
CASES = {"straight": ("직진 후 정지", [pub_rt((0.1, 0, 0), 10, 10), STOP]),
         "arc": ("전진하며 좌회전", [pub_rt((0.1, 0, 0.5), 10, 10), STOP]),
         "side": ("옆걸음", [pub_rt((0, 0.1, 0), 10, 10), STOP]),
         "wall": ("벽 쪽으로 0.8 m", [pub_rt((0.2, 0, 0), 10, 40), STOP])}


def read(name):
    with open(OUT / f"{name}.csv", encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def moving_time(rows):
    """속도가 1 cm/s보다 빠른 첫 시각과 마지막 시각 사이 = 실제로 움직인 시간"""
    t = [b["t"] for a, b in zip(rows, rows[1:])
         if ((b["x"] - a["x"]) ** 2 + (b["y"] - a["y"]) ** 2) ** 0.5 / max(b["t"] - a["t"], 1e-6) > 0.01]
    return t[-1] - t[0] if t else 0


if not (OUT / "wall.csv").exists():
    raise SystemExit("먼저 10 실습 112를 실행해 _out/*.csv를 만드세요.")

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, axes = plt.subplots(1, 4, figsize=(11, 3.2))
for ax, (name, (title, cmds)) in zip(axes, CASES.items()):
    model = run(cmds)
    rows = read(name)
    last = rows[-1]
    print(f"[{title}]")
    print(f"  운동학 모형  {fmt(model[-1])}   움직인 시간 {sum(s for _, s in cmds[:-1]):.1f}초")
    print(f"  Gazebo       {fmt((last['x'], last['y'], radians(last['yaw'])))}   움직인 시간 {moving_time(rows):.1f}초")
    ax.plot([p[0] for p in model], [p[1] for p in model], "--", label="운동학 모형")
    ax.plot([r["x"] for r in rows], [r["y"] for r in rows], label="Gazebo")
    if name == "wall":
        ax.axvline(0.6, color="gray", lw=4, alpha=0.5)
        ax.text(0.61, 0.02, "벽", fontsize=8)
    ax.set_title(title, fontsize=10)
    ax.set_aspect("equal", adjustable="datalim")
    ax.grid(alpha=0.3)
axes[0].legend(fontsize=8)
plt.tight_layout()
plt.show()
