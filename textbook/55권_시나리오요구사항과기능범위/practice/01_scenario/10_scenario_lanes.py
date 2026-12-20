# 11 실습 10 · 시나리오를 단계 표와 그림(누가 무엇을 하나, 줄마다 한 사람)으로
import matplotlib.pyplot as plt
from scenario_data import MAP, SCENARIO

print("시연 경기장")
for k, v in MAP.items():
    print(f"  {k}: {v}")

print("\n시나리오")
for i, (who, what) in enumerate(SCENARIO, 1):
    print(f"{i:3}. [{who}] {what}")

LANES = ["작업자", "관제", "DB", "로봇"]
count = {who: sum(1 for w, _ in SCENARIO if w == who) for who in LANES}
print("\n누가 몇 단계:", ", ".join(f"{k} {v}" for k, v in count.items()))
hand = sum(1 for a, b in zip(SCENARIO, SCENARIO[1:]) if a[0] != b[0])
print(f"주고받기(다른 줄로 넘어감) {hand}번: 이 자리마다 메시지나 API가 필요합니다")

plt.rcParams["font.family"] = "Malgun Gothic"
fig, ax = plt.subplots(figsize=(10, 3.4))
pts = [(i, LANES.index(who)) for i, (who, _) in enumerate(SCENARIO, 1)]
ax.plot([p[0] for p in pts], [p[1] for p in pts], color="gray", lw=1, zorder=1)
for (x, y), (_, what) in zip(pts, SCENARIO):
    ax.scatter(x, y, s=180, zorder=2)
    ax.text(x, y, str(x), ha="center", va="center", fontsize=8, color="white", zorder=3)
    ax.text(x, y + 0.3, what[:9] + ("…" if len(what) > 9 else ""), ha="center", fontsize=7)
ax.set_yticks(range(len(LANES)), LANES)
ax.set_ylim(-0.6, len(LANES) - 0.2)
ax.set_xticks(range(1, len(SCENARIO) + 1))
ax.set_xlabel("단계")
ax.grid(axis="y", alpha=0.3)
ax.set_title("물류 시나리오: 누가 무엇을 (선이 다른 줄로 넘어가는 곳 = 주고받기)", fontsize=10)
plt.tight_layout()
plt.show()
