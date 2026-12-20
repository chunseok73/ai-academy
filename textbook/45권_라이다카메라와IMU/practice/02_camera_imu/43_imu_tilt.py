# 45권 · 10 실습 43 가속도로 기울기, 자이로로 회전 각도 구하기
import csv
import math

import matplotlib.pyplot as plt

from ros_lib import HERE, show

show(["python3 imu_record.py"], bg=["python3 fake_imu.py"], wait=0.5)

with open(HERE / "_out" / "imu.csv", encoding="utf-8") as f:
    rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]
t = [r["t"] for r in rows]
tilt = [math.degrees(math.atan2(-r["ax"], math.hypot(r["ay"], r["az"]))) for r in rows]   # 가속도로 숙인 각도
pitch_g, yaw_g = [0.0], [0.0]                                                            # 자이로를 더해 감(적분)
for a, b in zip(rows, rows[1:]):
    dt = b["t"] - a["t"]
    pitch_g.append(pitch_g[-1] + math.degrees(b["gy"]) * dt)
    yaw_g.append(yaw_g[-1] + math.degrees(b["gz"]) * dt)
print(f"가속도로 본 가장 큰 숙임 {max(tilt):.1f}도, 자이로를 더한 회전 {yaw_g[-1]:.1f}도 "
      f"(실제로 돈 각도 0.5 rad/s × 4초 = {math.degrees(2.0):.1f}도)")

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, axes = plt.subplots(1, 3, figsize=(11.5, 3.4))
for key, color in (("ax", "crimson"), ("ay", "green"), ("az", "#1F4E79")):
    axes[0].plot(t, [r[key] for r in rows], color=color, lw=1, label=key)
axes[0].set_title("linear_acceleration (m/s²)", fontsize=10)
axes[1].plot(t, tilt, color="crimson", lw=1, label="가속도로 계산")
axes[1].plot(t, pitch_g, color="#1F4E79", lw=1.5, ls="--", label="자이로 y를 더함")
axes[1].set_title("앞으로 숙인 각도 (도)", fontsize=10)
axes[2].plot(t, yaw_g, color="#1F4E79", lw=1.5, label="자이로 z를 더함")
axes[2].axhline(math.degrees(2.0), color="gray", ls=":", label="실제로 돈 각도")
axes[2].set_title("제자리 회전 각도 (도)", fontsize=10)
for ax in axes:
    ax.set_xlabel("시간(초)")
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8, loc="center left")
fig.tight_layout()
plt.show()
