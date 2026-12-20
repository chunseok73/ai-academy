# 10 실습 107 · 로봇 없이 움직임 계산하기: 수업 11/24의 /cmd_vel 명령을 연습용 시뮬레이터로
import matplotlib.pyplot as plt
from sim_lib import fmt, pub_rt, run

STOP = pub_rt((0, 0, 0), 10, 3)                # 정지 메시지 3개 (-r 10 -t 3)
CASES = {
    "직진 후 정지 (x 0.1)": [pub_rt((0.1, 0, 0), 10, 10), STOP],
    "전진하며 좌회전 (x 0.1, z 0.5)": [pub_rt((0.1, 0, 0.5), 10, 10), STOP],
    "옆걸음 (y 0.1)": [pub_rt((0, 0.1, 0), 10, 10), STOP],
    "제자리 좌회전 (z 0.5)": [pub_rt((0, 0, 0.5), 10, 10), STOP],
    "전진하며 좌회전을 4번": [pub_rt((0.1, 0, 0.5), 10, 10)] * 4 + [STOP],
}

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, ax = plt.subplots(figsize=(7, 4.4))
for name, cmds in CASES.items():
    path = run(cmds)
    seconds = sum(s for _, s in cmds)
    print(f"{name:26} {seconds:4.1f}초 뒤  {fmt(path[-1])}")
    ax.plot([p[0] for p in path], [p[1] for p in path], label=name)
    ax.plot(*path[-1][:2], "o", color=ax.lines[-1].get_color())
ax.set_aspect("equal")
ax.set_xlabel("x (m, 처음 앞쪽)")
ax.set_ylabel("y (m, 처음 왼쪽)")
ax.grid(alpha=0.3)
ax.legend(fontsize=8, loc="upper left")
ax.set_title("속도 명령만으로 계산한 길 (점은 끝난 자리)")
plt.tight_layout()
plt.show()
