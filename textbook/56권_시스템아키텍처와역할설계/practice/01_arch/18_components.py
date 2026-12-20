# 11 실습 18 · 구성요소와 맡은 일, 아키텍처 그림
# 기능마다 주인이 하나인지 보고, 구성요소와 연결을 그림으로 그립니다.
from collections import Counter

import matplotlib.pyplot as plt
import networkx as nx
from matplotlib import font_manager

from arch_data import COMPONENTS, FEATURE_OWNER, LINKS

for name in ("Malgun Gothic", "NanumGothic"):
    if any(f.name == name for f in font_manager.fontManager.ttflist):
        plt.rcParams["font.family"] = name
        break

print("구성요소")
for name, (where, tech, job) in COMPONENTS.items():
    print(f"  {name:7} [{where}] {tech:28} {job}")

print("\n기능 -> 주인")
unknown = [f for f, owner in FEATURE_OWNER.items() if owner not in COMPONENTS]
for f, owner in FEATURE_OWNER.items():
    print(f"  {owner:7} <- {f}")
count = Counter(FEATURE_OWNER.values())
print("\n구성요소별 기능 수:", dict(count))
print("주인이 없는 구성요소:", [c for c in COMPONENTS if c not in count] or "없음")
print("없는 구성요소를 주인으로 적은 기능:", unknown or "없음")

# 그림: 왼쪽 관제 PC, 오른쪽 로봇
POS = {"web": (0, 2), "api": (1.2, 1), "db": (0, 0), "llm": (1.2, -0.6), "bridge": (2.8, 1), "robot": (4.0, 1)}
COLORS = {"REST": "#3b6fb6", "WebSocket": "#e0a030", "SQL": "#5a9e5a", "HTTP": "#9a5ab0",
          "ROS topic": "#c0504d", "ROS action": "#7f3b3b"}
G = nx.MultiDiGraph()
for lid, a, b, kind, text, size, hz in LINKS:
    if a != b:
        G.add_edge(a, b, kind=kind, lid=lid)
fig, ax = plt.subplots(figsize=(9, 5))
ax.axvspan(-0.6, 1.9, color="#eef3fb")
ax.axvspan(2.3, 4.6, color="#fbeeee")
ax.text(0.6, 2.6, "관제 PC", ha="center", fontsize=11)
ax.text(3.4, 2.6, "로봇", ha="center", fontsize=11)
nx.draw_networkx_nodes(G, POS, node_size=2200, node_color="white", edgecolors="black", ax=ax)
nx.draw_networkx_labels(G, POS, font_family=plt.rcParams["font.family"], ax=ax)
seen = Counter()
for a, b, d in G.edges(data=True):
    seen[(a, b)] += 1
    rad = 0.15 * seen[(a, b)] + (0.15 if (b, a) in seen else 0)
    nx.draw_networkx_edges(G, POS, edgelist=[(a, b)], edge_color=COLORS[d["kind"]], width=2,
                           connectionstyle=f"arc3,rad={rad}", arrowsize=15, node_size=2200, ax=ax)
for kind, c in COLORS.items():
    ax.plot([], [], color=c, lw=2, label=kind)
ax.legend(loc="lower right", fontsize=8)
ax.set_xlim(-0.6, 4.6)
ax.set_ylim(-1.2, 2.9)
ax.set_title("물류 로봇 시스템 아키텍처 (선 색 = 연결 방식)")
ax.axis("off")
plt.tight_layout()
plt.show()
