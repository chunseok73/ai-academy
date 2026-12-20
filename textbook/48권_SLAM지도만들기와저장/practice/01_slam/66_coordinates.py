# 48권 · 10 실습 66 지도 좌표와 칸 번호: 수업 1팀이 tf2_echo로 잰 좌표(11/30)를 지도 위에 찍기
import math

import matplotlib.pyplot as plt

from map_tools import HERE, extent, load_map

img, state, info = load_map(HERE / "course" / "team1_map.yaml")
h, w = img.shape
ox, oy, res = info["origin"][0], info["origin"][1], info["resolution"]
POINTS = {"Origin": (0.120, 0.008, -2.247), "Green": (0.617, 0.333, 85.672),     # 수업 11/30 tf2_echo map base_footprint
          "Red": (1.808, 0.420, -3.905), "Blue": (2.038, -0.261, -90.118)}        # Translation x, y와 RPY(도)의 yaw
STATE = {0: "빈 곳", 100: "벽", -1: "모름"}

print(f"지도 {w}×{h}칸, 칸 하나 {res} m, origin(그림 왼쪽 아래 모서리) = ({ox}, {oy})")
col0, row0 = (0 - ox) / res, h - 1 - (0 - oy) / res
print(f"지도 좌표 (0, 0) = SLAM을 시작한 로봇 자리 -> 왼쪽에서 {col0:.1f}칸, 위에서 {row0:.1f}칸")
for name, (x, y, yaw) in POINTS.items():
    col = int(math.floor((x - ox) / res))
    row = h - 1 - int(math.floor((y - oy) / res))
    print(f"{name:6s} ({x:6.3f}, {y:6.3f}) 방향 {yaw:7.2f}도 -> 칸 (행 {row:3d}, 열 {col:3d})  {STATE[int(state[row, col])]}")

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, ax = plt.subplots(figsize=(6.2, 6))
ax.imshow(img, cmap="gray", extent=extent(img, info), vmin=0, vmax=255)
COLORS = {"Origin": "black", "Green": "green", "Red": "red", "Blue": "blue"}
for name, (x, y, yaw) in POINTS.items():
    a = math.radians(yaw)
    ax.arrow(x, y, 0.3 * math.cos(a), 0.3 * math.sin(a), width=0.03, color=COLORS[name])
    ax.annotate(name, (x, y), xytext=(6, -12), textcoords="offset points", fontsize=8, color=COLORS[name])
ax.plot(ox, oy, "mo", ms=8)
ax.annotate("yaml origin\n(그림 왼쪽 아래)", (ox, oy), xytext=(8, 8), textcoords="offset points", fontsize=8, color="m")
ax.set_xlabel("x (m)")
ax.set_ylabel("y (m)")
ax.set_title("수업 1팀 지도와 잰 좌표 (화살표 = 로봇 방향)", fontsize=10)
ax.grid(alpha=0.3)
fig.tight_layout()
plt.show()
