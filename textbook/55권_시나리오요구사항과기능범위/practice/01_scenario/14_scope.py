# 11 실습 14 · 팀이 쓸 수 있는 날(용량) 안에서 기능 범위 고르기
# 규칙: M(꼭)을 모두 먼저 -> S(되면 좋음)는 가치/날 높은 순 -> C(여유 있으면)  넘치는 것은 '이번엔 안 함'
import matplotlib.pyplot as plt
from matplotlib import font_manager

from scenario_data import FEATURES

for name in ("Malgun Gothic", "NanumGothic"):
    if any(f.name == name for f in font_manager.fontManager.ttflist):
        plt.rcParams["font.family"] = name
        break
plt.rcParams["axes.unicode_minus"] = False

PEOPLE = 5        # 팀 인원
WORK_DAYS = 26    # 54권 일정표의 작업일
FOCUS = 0.6       # 수업, 회의, 오류 잡기 등을 빼고 기능 만드는 데 쓰는 비율
BUFFER = 0.15     # 마지막 통합·시연 연습용으로 남겨 둘 몫

capacity = PEOPLE * WORK_DAYS * FOCUS
budget = capacity * (1 - BUFFER)
print(f"용량 {PEOPLE}명 x {WORK_DAYS}일 x {FOCUS} = {capacity:.1f} 사람-일, 여유 {BUFFER:.0%} 빼면 {budget:.1f}")


def choose(features, budget):
    order = {"M": 0, "S": 1, "C": 2}
    ranked = sorted(features, key=lambda f: (order[f[1]], -f[2] / f[3]))
    used, inside, outside = 0, [], []
    for f in ranked:
        name, pri, value, days, _ = f
        if pri == "M" or used + days <= budget:
            used += days
            inside.append(f)
        else:
            outside.append(f)
    return inside, outside, used


inside, outside, used = choose(FEATURES, budget)
must = sum(f[3] for f in FEATURES if f[1] == "M")
print(f"M 기능만 {must}일" + ("  <- 용량을 넘음! 범위부터 줄여야 함" if must > budget else ""))
print("\n이번에 함:")
for name, pri, value, days, _ in inside:
    print(f"  {pri} {name:28} 가치 {value} 날 {days:2} 가치/날 {value / days:.2f}")
print("이번엔 안 함:")
for name, pri, value, days, _ in outside:
    print(f"  {pri} {name:28} 가치 {value} 날 {days:2}")
print(f"\n쓴 날 {used} / {budget:.1f}, 남은 날 {budget - used:.1f}")

# 인원이 줄면? (한두 명이 빠진 경우)
for people in (5, 4, 3):
    b = people * WORK_DAYS * FOCUS * (1 - BUFFER)
    ins, outs, u = choose(FEATURES, b)
    print(f"{people}명: 예산 {b:.1f}일, 함 {len(ins)}개, 안 함 {len(outs)}개, 쓴 날 {u}" + ("  (M만으로 넘침)" if u > b else ""))

fig, ax = plt.subplots(figsize=(8, 5))
left = 0
colors = {"M": "#3b6fb6", "S": "#e0a030", "C": "#999999"}
for name, pri, value, days, _ in inside:
    ax.barh(0, days, left=left, color=colors[pri], edgecolor="white")
    ax.text(left + days / 2, 0, name.split("(")[0][:6], ha="center", va="center", fontsize=7, rotation=90, color="white")
    left += days
left2 = 0
for name, pri, value, days, _ in outside:
    ax.barh(1, days, left=left2, color=colors[pri], edgecolor="white", alpha=0.5)
    ax.text(left2 + days / 2, 1, name.split("(")[0][:6], ha="center", va="center", fontsize=7, rotation=90)
    left2 += days
ax.axvline(budget, color="red", ls="--", label=f"예산 {budget:.1f}일")
ax.axvline(capacity, color="gray", ls=":", label=f"용량 {capacity:.1f}일")
ax.set_yticks([0, 1], ["이번에 함", "이번엔 안 함"])
ax.set_xlabel("사람-일")
ax.set_title("용량 안에서 고른 기능 범위 (파랑 M, 주황 S, 회색 C)")
ax.legend(loc="upper right")
plt.tight_layout()
plt.show()
