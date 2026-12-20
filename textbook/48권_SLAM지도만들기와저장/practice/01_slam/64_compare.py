# 48권 · 10 실습 64 만든 지도는 얼마나 맞을까: 진짜 경기장, 바퀴 위치(odom), SLAM 위치를 비교 (10 실습 63을 먼저 실행)
import csv
import math

import matplotlib.pyplot as plt
import numpy as np

from map_tools import HERE, extent, load_map

img, state, info = load_map(HERE / "saved_maps" / "map_study.yaml")
w_img, w_state, w_info = load_map()                     # 진짜 경기장
run = np.load(HERE / "_out" / "run.npz")
with open(HERE / "_out" / "run_path.csv", encoding="utf-8") as f:
    path = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]

# 1) SLAM 지도의 벽 칸이 진짜 벽에서 얼마나 떨어져 있나
h, w = state.shape
rows, cols = np.nonzero(state == 100)
wx = info["origin"][0] + (cols + 0.5) * info["resolution"]          # 칸 가운데의 지도 좌표 (m)
wy = info["origin"][1] + (h - 1 - rows + 0.5) * info["resolution"]
H = w_state.shape[0]
true_wall = np.argwhere(w_state == 100)
tx = w_info["origin"][0] + (true_wall[:, 1] + 0.5) * w_info["resolution"]
ty = w_info["origin"][1] + (H - 1 - true_wall[:, 0] + 0.5) * w_info["resolution"]
dist = np.array([np.min(np.hypot(tx - x, ty - y)) for x, y in zip(wx, wy)])
print(f"SLAM 지도: {w}×{h}칸 = {w * info['resolution']:.2f}×{h * info['resolution']:.2f} m, 벽 칸 {len(dist)}개")
print(f"벽 칸이 진짜 벽에서 떨어진 거리: 평균 {dist.mean() * 100:.1f} cm, 5 cm(한 칸) 이내 {np.mean(dist <= 0.05) * 100:.0f}%")

# 2) 주행이 끝났을 때 위치: 진짜, 바퀴 계산, SLAM
end = path[-1]
slam_end = run["slam"][-1]
print(f"끝 위치  진짜 ({end['x']:.2f}, {end['y']:.2f})   "
      f"바퀴 계산 ({end['odom_x']:.2f}, {end['odom_y']:.2f}) 차이 {math.hypot(end['odom_x'] - end['x'], end['odom_y'] - end['y']) * 100:.0f} cm   "
      f"SLAM ({slam_end[0]:.2f}, {slam_end[1]:.2f}) 차이 {math.hypot(slam_end[0] - end['x'], slam_end[1] - end['y']) * 100:.0f} cm")
print(f"끝 방향  바퀴 계산이 진짜보다 {math.degrees(math.remainder(end['odom_yaw'] - end['yaw'], 2 * math.pi)):.0f}도 더 돌았다고 계산")

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, axes = plt.subplots(1, 2, figsize=(11, 5.2))
ax = axes[0]
ax.imshow(img, cmap="gray", extent=extent(img, info), vmin=0, vmax=255)
ax.plot(tx, ty, "s", ms=1.2, color="crimson", alpha=0.35, label="진짜 벽")
ax.set_title("저장한 지도 map_study와 진짜 벽(빨강)", fontsize=10)
ax.legend(fontsize=8, loc="center")
ax = axes[1]
ax.plot([p["x"] for p in path], [p["y"] for p in path], color="black", lw=3, alpha=0.4, label="진짜 위치")
ax.plot([p["odom_x"] for p in path], [p["odom_y"] for p in path], color="darkorange", label="바퀴 계산(odom)")
ax.plot(run["slam"][:, 0], run["slam"][:, 1], color="#1F4E79", lw=1.2, label="SLAM 위치(map)")
ax.plot(0, 0, "k^", ms=9, label="출발 (0, 0)")
ax.set_aspect("equal")
ax.grid(alpha=0.3)
ax.set_title("지나간 길", fontsize=10)
ax.legend(fontsize=8)
for a in axes:
    a.set_xlabel("x (m)")
    a.set_ylabel("y (m)")
fig.tight_layout()
plt.show()
