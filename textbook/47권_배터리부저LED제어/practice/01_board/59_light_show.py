# 47권 · 10 실습 59 번갈아 깜빡이기와 보드 LED를 시간표로 그림
import csv

import matplotlib.pyplot as plt

from ros_lib import HERE, show

show(["python3 light_show.py"], bg=["python3 fake_board.py --ros-args -p out:=show"])

with open(HERE / "_out" / "show.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
t_end = max(float(r["t"]) for r in rows) + 0.3
plt.rcParams["font.family"] = "Malgun Gothic"
fig, ax = plt.subplots(figsize=(10, 2.8))
for y, idx in ((2, "1"), (1, "2")):                   # RGB 1, 2: 다음 명령까지 그 색
    ev = [r for r in rows if r["kind"] == "rgb" and r["a"] == idx]
    for k, r in enumerate(ev):
        t = float(r["t"])
        nxt = float(ev[k + 1]["t"]) if k + 1 < len(ev) else t_end
        rgb = tuple(int(r[c]) / 255 for c in "bcd")
        ax.barh(y, nxt - t, left=t, height=0.6, color=rgb if any(rgb) else "white", edgecolor="lightgray")
for r in [r for r in rows if r["kind"] == "led"]:    # 보드 LED: 켬/끔 시간표대로
    t, on, off, rep = float(r["t"]), float(r["b"]), float(r["c"]), int(r["d"])
    for j in range(rep):
        ax.barh(0, on, left=t + j * (on + off), height=0.6, color="orange")
ax.set_yticks([2, 1, 0])
ax.set_yticklabels(["RGB 1", "RGB 2", "보드 LED 1"])
ax.set_xlabel("보드가 명령을 받은 시각(초) — 흰 칸은 꺼짐")
ax.set_xlim(left=min(float(r["t"]) for r in rows) - 0.2)
ax.grid(axis="x", alpha=0.3)
fig.tight_layout()
plt.show()
