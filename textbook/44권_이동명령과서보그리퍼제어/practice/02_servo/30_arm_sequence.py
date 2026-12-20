# 44권 · 10 실습 30 동작 순서 실행과 서보 위치 그래프
import csv

import matplotlib.pyplot as plt

from ros_lib import HERE, show

show(["python3 arm_sequence.py"], bg=["python3 fake_arm.py"])

plt.rcParams["font.family"] = "Malgun Gothic"
with open(HERE / "_out" / "arm.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
t = [float(r["t"]) for r in rows]
fig, ax = plt.subplots(figsize=(9, 3.6))
ax.plot(t, [int(r["base"]) for r in rows], label="id1 베이스", color="#1F4E79")
ax.plot(t, [int(r["gripper"]) for r in rows], label="id10 그리퍼", color="crimson")
ax.axhline(500, color="gray", lw=0.8, ls="--")
ax.set_xlabel("시간(초)")
ax.set_ylabel("서보 값")
ax.set_title("/study_arm/state 로 받은 서보 위치")
ax.grid(alpha=0.3)
ax.legend(loc="lower left")
fig.tight_layout()
plt.show()
