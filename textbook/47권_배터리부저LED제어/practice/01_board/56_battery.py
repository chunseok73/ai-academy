# 47권 · 10 실습 56 배터리 전압이 내려가는 모습 (연습용 보드를 빨리 닳게: 1초에 5번 알리고 1초에 60 mV씩 줄어듦)
import csv

import matplotlib.pyplot as plt

from ros_lib import HERE, show

show(["python3 battery_watch.py 50"],
     bg=["python3 fake_board.py --ros-args -p start_mv:=7400 -p drain:=60.0 -p battery_hz:=5.0"])

with open(HERE / "_out" / "battery.csv", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
plt.rcParams["font.family"] = "Malgun Gothic"
fig, ax = plt.subplots(figsize=(9, 3.4))
i = [int(r["i"]) for r in rows]
ax.plot(i, [int(r["mv"]) / 1000 for r in rows], ".", color="gray", label="받은 값 (잡음 있음)")
ax.plot(i, [float(r["avg_v"]) for r in rows], color="#1F4E79", lw=2, label="최근 10개 평균")
ax.axhline(7.0, color="crimson", ls="--", label="경고 7.0 V")
ax.set_xlabel("받은 순서 (1초에 5개)")
ax.set_ylabel("전압 (V)")
ax.set_title("/study_board/battery", fontsize=10)
ax.grid(alpha=0.3)
ax.legend(fontsize=8)
fig.tight_layout()
plt.show()
