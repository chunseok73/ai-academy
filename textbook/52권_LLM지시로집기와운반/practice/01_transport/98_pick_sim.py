# 52권 · 10 실습 98 집기 정렬: 수업 12/02·12/03에 고친 세 값(P, d_y, 집기 기준점)을 연습용 모형으로 비교
import matplotlib.pyplot as plt

from pick_sim import GRAB, approach, distance_of

CASES = [("원래 값", 0.0015, 10, 97), ("P만 0.0008", 0.0008, 10, 97), ("기준점만 (320, 240)", 0.0015, 10, 240),
         ("P와 기준점", 0.0008, 10, 240), ("고친 값 모두 (d_y 15)", 0.0008, 15, 240)]
print(f"팔이 잡을 수 있는 거리 {GRAB[0]}~{GRAB[1]} m, 출발 거리 0.62 m. 다섯 번씩(잡음이 다르게) 실행")
print(f"{'경우':22s} {'P':>7s} {'d_y':>4s} {'기준 y':>6s} {'목표 거리':>8s}  멈춘 시각(평균)  멈춘 거리(평균)  잡은 횟수")
runs = {}
for name, P, d_y, stop_y in CASES:
    rs = [approach(P, d_y, stop_y, seed=s) for s in range(5)]
    runs[name] = rs[0]
    t = sum(r["time"] for r in rs) / len(rs)
    d = sum(r["final"] for r in rs) / len(rs)
    print(f"{name:22s} {P:7.4f} {d_y:4d} {stop_y:6d} {distance_of(stop_y):8.3f} m  {t:9.1f}초  {d:12.3f} m     "
          f"{sum(r['ok'] for r in rs)}/5")

plt.rcParams["font.family"] = "Malgun Gothic"
fig, ax = plt.subplots(figsize=(8, 3.6))
for name in ("원래 값", "기준점만 (320, 240)", "고친 값 모두 (d_y 15)"):
    log = runs[name]["log"]
    ax.plot([r[0] for r in log], [r[2] for r in log], label=name)
ax.axhspan(*GRAB, color="green", alpha=0.15, label="팔이 잡는 거리")
ax.axhline(distance_of(240), color="gray", ls=":", lw=1)
ax.set_xlabel("시간 (초)")
ax.set_ylabel("큐브까지 거리 (m)")
ax.legend(fontsize=8)
ax.set_title("큐브에 다가가기 (seed 0)", fontsize=10)
fig.tight_layout()
plt.show()
