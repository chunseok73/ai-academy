# 10 실습 109 · 메카넘 바퀴 네 개가 각각 어떻게 도는가 (+ 앞으로, - 뒤로, 단위 rad/s)
from sim_lib import body_speed, wheel_speeds

MOVES = {
    "앞으로 (x 0.1)": (0.1, 0, 0),
    "왼쪽 옆걸음 (y 0.1)": (0, 0.1, 0),
    "제자리 좌회전 (z 0.5)": (0, 0, 0.5),
    "앞으로 가며 좌회전": (0.1, 0, 0.5),
    "왼쪽 앞 대각선": (0.1, 0.1, 0),
}
print(f"{'움직임':16} {'왼앞':>7} {'오른앞':>7} {'왼뒤':>7} {'오른뒤':>7}   거꾸로 계산한 (x, y, z)")
for name, v in MOVES.items():
    w = wheel_speeds(*v)
    back = tuple(round(a, 3) + 0 for a in body_speed(w))
    print(f"{name:16} " + " ".join(f"{a:+7.2f}" for a in w) + f"   {back}")
