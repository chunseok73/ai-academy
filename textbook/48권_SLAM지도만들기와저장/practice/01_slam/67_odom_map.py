# 48권 · 10 실습 67 SLAM이 없으면? 같은 라이다 기록을 '바퀴 위치'로 붙인 지도와 'SLAM 위치'로 붙인 지도 (10 실습 63을 먼저 실행)
import matplotlib.pyplot as plt
import numpy as np

from map_tools import HERE

run = np.load(HERE / "_out" / "run.npz")
ranges = run["ranges"]
ANG = -np.pi + np.arange(ranges.shape[1]) * (2 * np.pi / ranges.shape[1])     # 빔 각도 (45권 10 실습 35)
RES, LO, HI = 0.05, -3.0, 3.0                                                 # 칸 5 cm, -3~3 m 범위만


def stitch(poses):
    """위치마다 라이다가 닿은 점을 지도 좌표로 옮겨 칸마다 센 그림"""
    n = int((HI - LO) / RES)
    grid = np.zeros((n, n))
    for (x, y, yaw), r in zip(poses, ranges):
        ok = np.isfinite(r) & (r > 0.12) & np.isfinite(yaw)                  # inf, 0, 위치를 모를 때는 뺌
        px = x + r[ok] * np.cos(yaw + ANG[ok])                                # 로봇 기준 -> 지도 기준 (44권 10 실습 23)
        py = y + r[ok] * np.sin(yaw + ANG[ok])
        c = ((px - LO) / RES).astype(int)
        rr = (n - 1 - (py - LO) / RES).astype(int)
        inside = (c >= 0) & (c < n) & (rr >= 0) & (rr < n)
        np.add.at(grid, (rr[inside], c[inside]), 1)
    return grid


print(f"라이다 기록 {len(ranges)}장 (로봇이 5 cm 가거나 0.05 rad 돌 때마다 한 장)")
plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, axes = plt.subplots(1, 2, figsize=(11, 5.3))
for ax, key, title in ((axes[0], "odom", "바퀴 위치(odom)로 붙임"), (axes[1], "slam", "SLAM 위치(map)로 붙임")):
    g = stitch(run[key])
    print(f"{title}: 점이 찍힌 칸 {(g > 0).sum()}개")
    ax.imshow(np.minimum(g, 5), cmap="Greys", extent=[LO, HI, LO, HI], vmin=0, vmax=5)
    ax.set_title(f"{title}\n점이 찍힌 칸 {(g > 0).sum()}개", fontsize=10)
    ax.set_xlabel("x (m)")
    ax.grid(alpha=0.3)
axes[0].set_ylabel("y (m)")
fig.tight_layout()
plt.show()
