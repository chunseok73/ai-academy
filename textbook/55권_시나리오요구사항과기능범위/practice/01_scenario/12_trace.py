# 11 실습 12 · 추적표: 시나리오 단계 <-> 요구사항 <-> 기능이 서로 빠짐없이 이어지는지
import matplotlib.pyplot as plt
from scenario_data import FEATURES, REQS, SCENARIO

ids = [r[0] for r in REQS]
grid = [[1 if step in r[3] else 0 for r in REQS] for step in range(1, len(SCENARIO) + 1)]

no_req = [i for i, row in enumerate(grid, 1) if not any(row)]
print("요구사항이 없는 시나리오 단계:", [f"{i}. {SCENARIO[i - 1][1]}" for i in no_req] or "없음")
no_step = [r[0] for r in REQS if not r[3]]
print("시나리오에 없는 요구사항:", no_step or "없음", "(보안 같은 공통 규칙은 단계가 없을 수 있음)")

used = {rid for f in FEATURES for rid in f[4]}
print("어느 기능에도 없는 요구사항:", sorted(set(ids) - used) or "없음")
print("요구사항이 없는 기능:", [f[0] for f in FEATURES if not f[4]])

plt.rcParams["font.family"] = "Malgun Gothic"
fig, ax = plt.subplots(figsize=(8, 4))
ax.imshow(grid, cmap="Blues", aspect="auto", vmin=0, vmax=1.4)
ax.set_xticks(range(len(ids)), ids, rotation=90, fontsize=8)
ax.set_yticks(range(len(SCENARIO)), [f"{i}. {s[1][:12]}" for i, s in enumerate(SCENARIO, 1)], fontsize=7)
for y, row in enumerate(grid):
    for x, v in enumerate(row):
        if v:
            ax.text(x, y, "●", ha="center", va="center", fontsize=7, color="white")
ax.set_title("추적표: 빈 줄 = 요구사항이 없는 단계, 빈 칸 = 시나리오가 없는 요구사항", fontsize=9)
plt.tight_layout()
plt.show()
