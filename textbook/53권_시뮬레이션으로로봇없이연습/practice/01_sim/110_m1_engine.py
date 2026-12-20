# 10 실습 110 · M1 연습장의 엔진을 화면 없이 돌리기: 수업 12/03의 집기·놓기 명령 그대로
import matplotlib.pyplot as plt
from m1_lib import class_data, load_engine, play

engine = load_engine()

# 수업 12/03 명령 (M1-Lab/guide/class-commands.txt와 같음). 두 동작을 한 번에 보내는 것
LINE = """ros2 topic pub --once /agent_process/result std_msgs/msg/String "{data: '{\\"action\\": [\\"pick(''red cube'')\\", \\"place(''red box'')\\"], \\"response\\": \\"test\\"}'}\""""
data = class_data(LINE)
print("data 글:", data)
seq = engine.decode(data)                       # 연습장이 할 일로 바꿈
print("할 일:", seq)

lab = engine.Lab()
print("처음 큐브 자리:", [round(v, 3) for v in lab.cube], " 로봇 자리:", [round(v, 3) for v in lab.base])
lab.action(seq)
log, path = play(lab)
for t, phase in log:
    print(f"{t:5.2f}초  {phase}")
s = lab.state()
print("사건:", s["events"], " 집고 있음:", s["held"], " 상자 안:", s["delivered"])
print("끝난 큐브 자리:", [round(v, 3) for v in s["cube"]], " 상자 가운데:", engine.BIN)

plt.rcParams["font.family"] = "Malgun Gothic"
plt.rcParams["axes.unicode_minus"] = False
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.4))
a1.plot([p[1] for p in path], [p[2] for p in path], label="로봇(base)")
a1.plot([p[3] for p in path], [p[4] for p in path], label="큐브")
a1.plot(*engine.BIN, "s", ms=12, mfc="none", color="red", label="상자")
a1.set_aspect("equal"); a1.grid(alpha=0.3); a1.legend(fontsize=8); a1.set_title("위에서 본 자리 (m)")
a2.plot([p[0] for p in path], [p[5] for p in path])
a2.set_xlabel("시간 (초)"); a2.set_ylabel("큐브 높이 z (m)"); a2.grid(alpha=0.3); a2.set_title("큐브 높이: 집기 → 운반 → 놓기")
plt.tight_layout()
plt.show()
