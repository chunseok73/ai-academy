# 11 실습 22 · 시퀀스 그림: '물 하나 가져와' 한 건이 구성요소 사이를 어떻게 오가고 몇 초 걸리나
# 각 메시지에 걸리는 시간은 arch_data의 가정값 + 로봇 동작 시간 가정. N-03(2분 안)과 비교합니다.
import matplotlib.pyplot as plt
from matplotlib import font_manager

from arch_data import COMPONENTS, LATENCY_MS, LINKS

for name in ("Malgun Gothic", "NanumGothic"):
    if any(f.name == name for f in font_manager.fontManager.ttflist):
        plt.rcParams["font.family"] = name
        break

BY_ID = {l[0]: l for l in LINKS}
# (연결 ID, 화살표 글, 받은 쪽이 일하는 초)  일하는 초는 교재 가정
FLOW = [
    ("L2", "말을 글로", 1.5),
    ("L3", "POST /commands", 0.1),
    ("L4", "계획 묻기", 20.0),
    ("L5", "INSERT 대기", 0.0),
    ("L6", "작업 보내기", 0.0),
    ("L7", "선반 A로 이동", 25.0),
    ("L7", "빨간 큐브 집기", 20.0),
    ("L7", "포장대로 이동", 25.0),
    ("L7", "놓기", 8.0),
    ("L11", "PATCH 완료", 0.1),
    ("L12", "UPDATE 완료", 0.0),
    ("L6", "결과 말하기", 2.0),
]

t, events = 0.0, []
for lid, text, work in FLOW:
    _, a, b, kind, *_ = BY_ID[lid]
    hop = LATENCY_MS[kind] / 1000 if kind != "HTTP" else 0.05
    events.append((t, t + hop, a, b, text))
    t += hop + work
total = t
print(f"메시지 {len(FLOW)}개, 처음부터 끝까지 약 {total:.0f}초 -> N-03(120초 안): {'통과' if total <= 120 else '실패'}")
moving = sum(w for lid, text, w in FLOW if lid == "L7")
print(f"  로봇이 움직이고 집는 시간 {moving:.0f}초({moving / total:.0%}), LLM 기다리기 20초({20 / total:.0%})")
print(f"  이동이 25초 -> 40초로 늘면: {total + 30:.0f}초 -> {'통과' if total + 30 <= 120 else '실패'}")

names = ["robot", "bridge", "api", "llm", "db", "web"]       # 메시지가 덜 겹치는 순서
x = {n: i for i, n in enumerate(names)}
rows = [e for e in events if e[2] != e[3]]
fig, ax = plt.subplots(figsize=(9, 6))
for n in names:
    ax.plot([x[n], x[n]], [0, len(rows) + 0.5], color="gray", lw=1, ls=":")
    ax.text(x[n], -0.2, n, ha="center", fontsize=10, bbox=dict(fc="white", ec="black"))
for k, (t0, t1, a, b, text) in enumerate(rows, 1):
    ax.annotate("", xy=(x[b], k), xytext=(x[a], k), arrowprops=dict(arrowstyle="->", color="#3b6fb6", lw=1.5))
    ax.text((x[a] + x[b]) / 2, k - 0.15, f"{text}  ({t0:.0f}초)", ha="center", fontsize=8)
ax.set_ylim(len(rows) + 0.7, -0.7)
ax.set_xlim(-0.7, len(names) - 0.3)
ax.set_axis_off()
ax.set_title(f"'물 하나 가져와' 시퀀스 그림: 위에서 아래로 차례, 괄호는 시작 시각 (모두 약 {total:.0f}초)")
plt.tight_layout()
plt.show()
