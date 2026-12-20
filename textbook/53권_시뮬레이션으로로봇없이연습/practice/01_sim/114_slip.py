# 10 실습 114 · 바퀴가 조금씩 미끄러지면: 같은 명령을 20번 실행해 도착 자리가 얼마나 흩어지는지
import statistics

import matplotlib.pyplot as plt
from sim_lib import fmt, pi, run

# 앞으로 1 m(0.2 m/s로 5초) -> 왼쪽으로 90도(0.5 rad/s로 pi초) -> 앞으로 0.5 m
COURSE = [((0.2, 0, 0), 5.0), ((0, 0, 0.5), pi), ((0.2, 0, 0), 2.5)]
print("미끄러짐 없음:", fmt(run(COURSE)[-1]))

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, ax = plt.subplots(figsize=(5.6, 4.6))
for slip, color in ((0.02, "tab:blue"), (0.05, "tab:orange"), (0.10, "tab:red")):
    ends = []
    for seed in range(20):
        path = run(COURSE, slip=slip, seed=seed)
        ends.append(path[-1])
        if seed < 3:
            ax.plot([p[0] for p in path], [p[1] for p in path], color=color, alpha=0.4, lw=0.8)
    xs, ys = [e[0] for e in ends], [e[1] for e in ends]
    far = max(((x - 1) ** 2 + (y - 0.5) ** 2) ** 0.5 for x, y in zip(xs, ys))
    print(f"미끄러짐 ±{slip * 100:.0f}%: x 평균 {statistics.mean(xs):.3f} (표준편차 {statistics.stdev(xs) * 100:.1f} cm), "
          f"y 평균 {statistics.mean(ys):.3f} (표준편차 {statistics.stdev(ys) * 100:.1f} cm), 가장 먼 것 {far * 100:.1f} cm")
    ax.scatter(xs, ys, s=14, color=color, label=f"±{slip * 100:.0f}%")
ax.plot(1, 0.5, "k+", ms=14, label="목표 (1, 0.5)")
ax.set_aspect("equal")
ax.grid(alpha=0.3)
ax.legend(fontsize=8)
ax.set_title("같은 명령 20번의 도착 자리")
plt.tight_layout()
plt.show()
