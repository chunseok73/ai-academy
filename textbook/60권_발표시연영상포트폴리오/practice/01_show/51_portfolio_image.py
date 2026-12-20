# 11 실습 51 · 이력서에 붙일 "한눈에" 그림: 아키텍처 + 구현 기술 + 숫자 세 개
# 면접관은 그림 한 장을 몇 초 봅니다. 상자는 적게, 글자는 크게, 숫자는 확인된 것만 씁니다.
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

for name in ("Malgun Gothic", "NanumGothic"):
    if any(f.name == name for f in font_manager.fontManager.ttflist):
        plt.rcParams["font.family"] = name
        break

# 상자: 이름 -> (x, y, 기술, 색)   56권 아키텍처를 발표용으로 줄인 것
BOXES = {"관제 화면": (0.0, 2.0, "HTML + JS", "#dbe7f6"), "API 서버": (2.6, 2.0, "FastAPI", "#dbe7f6"),
         "DB": (2.6, 0.4, "MariaDB", "#e3f1e3"), "LLM": (5.2, 2.0, "Ollama qwen2.5", "#efe3f4"),
         "로봇": (5.2, 0.4, "ROS 2 Nav2", "#f6e0df")}
ARROWS = [("관제 화면", "API 서버", "REST, WebSocket"), ("API 서버", "LLM", "말 -> 계획"),
          ("API 서버", "DB", "작업, 위치"), ("API 서버", "로봇", "작업, 비상 정지")]
# 숫자: (값, 설명)  - 앞 권에서 이 PC로 확인한 것만
NUMBERS = [("21개", "자동 시험 통과 (58권)"), ("80초", "물 한 병 가져오기, 가짜 로봇 (58권)"),
           ("3개", "꼭 필요한 패키지만 버전 고정 (59권)")]
W, H = 1.7, 0.9

fig = plt.figure(figsize=(10, 5.2))
ax = fig.add_axes([0.02, 0.05, 0.64, 0.85])
for name, (x, y, tech, color) in BOXES.items():
    ax.add_patch(FancyBboxPatch((x, y), W, H, boxstyle="round,pad=0.05", fc=color, ec="#333333"))
    ax.text(x + W / 2, y + H * 0.62, name, ha="center", va="center", fontsize=13, weight="bold")
    ax.text(x + W / 2, y + H * 0.25, tech, ha="center", va="center", fontsize=9, color="#333333")
for a, b, label in ARROWS:
    (xa, ya, *_), (xb, yb, *_) = BOXES[a], BOXES[b]
    if ya == yb:
        start, end = (xa + W + 0.05, ya + H / 2), (xb - 0.05, yb + H / 2)
    else:
        start, end = (xa + W / 2 + (0.3 if xb > xa else 0), ya - 0.05), (xb + W / 2 - (0.3 if xb > xa else 0), yb + H + 0.05)
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle="<|-|>", mutation_scale=14, color="#555555", lw=1.5))
    ax.text((start[0] + end[0]) / 2, (start[1] + end[1]) / 2 + (0.15 if ya == yb else 0), label, ha="center", fontsize=8,
            bbox={"fc": "white", "ec": "none", "pad": 1})
ax.set_xlim(-0.2, 7.1)
ax.set_ylim(0.1, 3.2)
ax.axis("off")
fig.text(0.02, 0.93, "말로 시키는 물류 로봇", fontsize=18, weight="bold")

for i, (value, text) in enumerate(NUMBERS):
    y = 0.70 - i * 0.24
    fig.text(0.70, y, value, fontsize=26, weight="bold", color="#2b5d8a")
    fig.text(0.70, y - 0.06, text, fontsize=9, color="#444444")
OUT = Path(__file__).with_name("_out")
OUT.mkdir(exist_ok=True)
fig.savefig(OUT / "portfolio.png", dpi=150)
print("저장: _out/portfolio.png", (OUT / "portfolio.png").stat().st_size // 1024, "KB")
print(f"상자 {len(BOXES)}개, 화살표 {len(ARROWS)}개, 숫자 {len(NUMBERS)}개 (상자가 7개를 넘으면 한눈에 안 들어옴)")
plt.show()
