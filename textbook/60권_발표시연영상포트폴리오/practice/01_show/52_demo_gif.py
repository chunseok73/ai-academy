# 11 실습 52 · 시연 움짤(GIF): 59권 positions.json의 좌표로 로봇이 도는 길을 짧은 움직이는 그림으로
# 진짜 시연 영상이 있으면 그것을 줄여 쓰고, 이 실습은 "길이, 크기, 빠르기"를 정하는 연습입니다.
import json
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.animation import FuncAnimation, PillowWriter

for name in ("Malgun Gothic", "NanumGothic"):
    if any(f.name == name for f in font_manager.fontManager.ttflist):
        plt.rcParams["font.family"] = name
        break

HERE = Path(__file__).resolve().parent
places = json.loads((HERE / "positions.json").read_text(encoding="utf-8"))["places"]
ROUTE = ["충전 자리", "선반 A", "포장대", "충전 자리"]      # 물 한 병 가져오기
REAL_SECONDS_PER_LEG = 25                                   # 58권 가짜 로봇의 이동 가정
FPS, FRAMES_PER_LEG, HOLD = 10, 15, 8                       # 한 구간 1.5초, 장소마다 0.8초 멈춤

pts = []                                                    # (x, y, 글)
for a, b in zip(ROUTE, ROUTE[1:]):
    (xa, ya), (xb, yb) = (places[a]["x"], places[a]["y"]), (places[b]["x"], places[b]["y"])
    pts += [(xa + (xb - xa) * i / FRAMES_PER_LEG, ya + (yb - ya) * i / FRAMES_PER_LEG, f"{a} -> {b}")
            for i in range(FRAMES_PER_LEG)]
    pts += [(xb, yb, f"{b} 도착")] * HOLD

fig, ax = plt.subplots(figsize=(4, 4), dpi=80)
for name, p in places.items():
    ax.plot(p["x"], p["y"], "s", color="#999999")
    ax.text(p["x"] + 0.05, p["y"] + 0.05, name, fontsize=8)
trail, = ax.plot([], [], "-", color="#3b6fb6", lw=2)
robot, = ax.plot([], [], "o", color="#c0504d", ms=12)
title = ax.set_title("")
ax.set_xlim(-1.0, 0.7)
ax.set_ylim(-1.4, 1.3)
ax.set_aspect("equal")
ax.set_xticks([])
ax.set_yticks([])


def draw(i):
    x, y, text = pts[i]
    trail.set_data([p[0] for p in pts[:i + 1]], [p[1] for p in pts[:i + 1]])
    robot.set_data([x], [y])
    title.set_text(text)
    return trail, robot, title


out = HERE / "_out"
out.mkdir(exist_ok=True)
FuncAnimation(fig, draw, frames=len(pts), blit=False).save(out / "demo.gif", writer=PillowWriter(fps=FPS))
seconds = len(pts) / FPS
real = REAL_SECONDS_PER_LEG * (len(ROUTE) - 1)
size_kb = (out / "demo.gif").stat().st_size / 1024
print(f"프레임 {len(pts)}장, {FPS}fps -> {seconds:.1f}초 (실제 이동 {real}초를 {real / seconds:.0f}배 빠르게)")
print(f"크기 {size_kb:.0f} KB, {fig.get_size_inches()[0] * fig.dpi:.0f}x{fig.get_size_inches()[1] * fig.dpi:.0f} 픽셀")
print("이력서, 노션에 넣기 좋은 기준(교재 예시): 10초 안, 2 MB 안 ->",
      "OK" if seconds <= 10 and size_kb <= 2048 else "줄이기")

# 교재에는 움직이는 그림을 넣을 수 없으므로 네 장면을 나란히 보여 줌
plt.close(fig)
picks = [0, FRAMES_PER_LEG + HOLD - 1, 2 * (FRAMES_PER_LEG + HOLD) - 1, len(pts) - 1]
fig2, axes = plt.subplots(1, 4, figsize=(11, 3))
for k, (ax2, i) in enumerate(zip(axes, picks), 1):
    for name, p in places.items():
        ax2.plot(p["x"], p["y"], "s", color="#999999", ms=4)
        if k == 1 and name in ROUTE:
            ax2.text(p["x"] + 0.05, p["y"] - 0.12, name, fontsize=7)
    ax2.plot([p[0] for p in pts[:i + 1]], [p[1] for p in pts[:i + 1]], "-", color="#3b6fb6", lw=2)
    ax2.plot(pts[i][0], pts[i][1], "o", color="#c0504d", ms=9)
    ax2.set_title(f"{k}. {pts[i][2]} ({i / FPS:.1f}초)", fontsize=9)
    ax2.set_xlim(-1.0, 0.7)
    ax2.set_ylim(-1.4, 1.3)
    ax2.set_aspect("equal")
    ax2.set_xticks([])
    ax2.set_yticks([])
fig2.suptitle("demo.gif의 네 장면")
plt.tight_layout()
plt.show()
