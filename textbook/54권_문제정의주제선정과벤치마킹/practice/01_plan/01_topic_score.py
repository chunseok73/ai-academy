# 11 실습 1 · 주제 고르기 점수표: 기준마다 팀 평균 점수 × 가중치를 더해 순위 매기기
import matplotlib.pyplot as plt
from plan_data import CRITERIA, SCORES, TOPICS

names = list(CRITERIA)
weights = [w for _, w in CRITERIA.values()]
print("기준과 가중치:", ", ".join(f"{n} {w:.2f}" for n, w in zip(names, weights)), f"(합 {sum(weights):.2f})")


def team_mean(rows):
    """팀원 점수 표(행: 사람) -> 기준별 평균"""
    return [sum(col) / len(col) for col in zip(*rows)]


table = {}
for topic, rows in SCORES.items():
    mean = team_mean(rows)
    parts = [m * w for m, w in zip(mean, weights)]       # 기준마다 몫
    table[topic] = (sum(parts), mean, parts)

print(f"\n{'순위':4} {'주제':16} {'총점':>5}   " + " ".join(f"{n:>6}" for n in names))
for rank, (topic, (total, mean, _)) in enumerate(sorted(table.items(), key=lambda kv: -kv[1][0]), 1):
    print(f"{rank:4} {topic:16} {total:5.2f}   " + " ".join(f"{m:6.1f}" for m in mean))
best = max(table, key=lambda t: table[t][0])
print(f"\n1위: {best} - {TOPICS[best]}")

plt.rcParams["font.family"] = "Malgun Gothic"
fig, ax = plt.subplots(figsize=(8, 3.4))
order = sorted(table, key=lambda t: table[t][0])
left = [0] * len(order)
for i, n in enumerate(names):
    vals = [table[t][2][i] for t in order]
    ax.barh(order, vals, left=left, label=n)
    left = [a + b for a, b in zip(left, vals)]
for y, t in enumerate(order):
    ax.text(table[t][0] + 0.03, y, f"{table[t][0]:.2f}", va="center", fontsize=9)
ax.set_xlim(0, 5.3)
ax.set_xlabel("총점 (5점 만점, 색은 기준마다 몫)")
ax.legend(fontsize=8, ncol=5, loc="lower center", bbox_to_anchor=(0.5, 1.0))
plt.tight_layout()
plt.show()
