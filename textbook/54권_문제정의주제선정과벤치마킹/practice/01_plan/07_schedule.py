# 11 실습 7 · 일정 거꾸로 세기: 수업 12/15 일정에서 일하는 날 수를 세고, 구현 기간을 주마다 나눠 그림으로
from datetime import timedelta

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from plan_data import EVENTS, HOLIDAYS, PLAN


def workdays(start, end, holidays=HOLIDAYS):
    """start~end(둘 다 포함)에서 토·일과 공휴일을 뺀 날 목록"""
    days, d = [], start
    while d <= end:
        if d.weekday() < 5 and d not in holidays:
            days.append(d)
        d += timedelta(days=1)
    return days


for name, s, e in PLAN:
    w = workdays(s, e)
    print(f"{name}: {s} ~ {e}  달력 {(e - s).days + 1}일, 일하는 날 {len(w)}일")
print("구현 기간의 공휴일:", ", ".join(f"{d}({n})" for d, n in HOLIDAYS.items() if PLAN[1][1] <= d <= PLAN[1][2]))

# 구현 기간을 주(월~금)로 나누고 주마다 목표 하나 (11-5 "가장 작은 동작부터")
GOALS = ["한 대가 한 번 운반(연습용 노드)", "관제 화면에 위치 보이기", "주문 DB와 대기열",
         "로봇에서 한 번 운반", "전체 연결과 비상 정지", "시험·영상·리허설"]
days = workdays(PLAN[1][1], PLAN[1][2])
weeks = {}
for d in days:
    weeks.setdefault(d.isocalendar()[1], []).append(d)
print("\n주  기간                      일하는 날  목표")
for i, (wk, ds) in enumerate(weeks.items()):
    goal = GOALS[i] if i < len(GOALS) else "-"
    print(f"{i + 1:2}  {ds[0]} ~ {ds[-1]}  {len(ds):5}일    {goal}")
if len(weeks) != len(GOALS):
    print(f"주는 {len(weeks)}개, 목표는 {len(GOALS)}개: 맞춰 주세요")

plt.rcParams["font.family"] = "Malgun Gothic"
fig, ax = plt.subplots(figsize=(9, 3.2))
for i, (wk, ds) in enumerate(weeks.items()):
    ax.barh(i, (ds[-1] - ds[0]).days + 1, left=mdates.date2num(ds[0]), color="tab:blue", alpha=0.7)
    ax.text(mdates.date2num(ds[-1]) + 1.2, i, GOALS[i] if i < len(GOALS) else "-", va="center", fontsize=8)
for name, d in EVENTS.items():
    ax.axvline(mdates.date2num(d), color="tab:red", lw=1)
    ax.text(mdates.date2num(d), -0.9, name, rotation=90, fontsize=7, va="bottom", ha="right", color="tab:red")
for d, n in HOLIDAYS.items():
    ax.axvspan(mdates.date2num(d), mdates.date2num(d) + 1, color="gray", alpha=0.3)
ax.set_yticks(range(len(weeks)), [f"{i + 1}주" for i in range(len(weeks))])
ax.invert_yaxis()
ax.xaxis.set_major_formatter(mdates.DateFormatter("%m/%d"))
ax.set_xlim(mdates.date2num(PLAN[0][1]), mdates.date2num(EVENTS["수료"]) + 12)
ax.set_title("구현 기간의 주별 목표 (빨간 선: 발표 등, 회색: 공휴일)", fontsize=10)
plt.tight_layout()
plt.show()
