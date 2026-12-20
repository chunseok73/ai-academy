# 10 실습 116 해답: sim_lib을 assert로 시험 (M1 연습장 lab/selftest.py와 같은 생각)
# 확인: 01_sim 폴더에서  py 116_make_it_check.py ..\answers\10_116_my_selftest_answer\my_selftest.py
from math import cos, degrees, pi, sin

from sim_lib import body_speed, run, wheel_speeds

x, y, h = run([((0.1, 0, 0), 1.0)])[-1]                      # 1 직진
assert abs(x - 0.1) < 0.001 and abs(y) < 1e-9, (x, y)

x, y, h = run([((0, 0.1, 0), 1.0)])[-1]                      # 2 옆걸음
assert abs(y - 0.1) < 0.001 and abs(x) < 1e-9 and h == 0, (x, y, h)

x, y, h = run([((0, 0, 0.5), pi)])[-1]                       # 3 제자리 90도
assert abs(degrees(h) - 90) < 0.5 and abs(x) < 1e-9 and abs(y) < 1e-9, (x, y, degrees(h))

assert [w > 0 for w in wheel_speeds(0, 0.1, 0)] == [False, True, True, False]   # 4 옆걸음 바퀴 부호

for v in ((0.1, 0, 0), (0, 0.1, 0), (0, 0, 0.5), (0.12, -0.05, 0.3)):            # 5 되돌리기
    assert all(abs(a - b) < 1e-9 for a, b in zip(body_speed(wheel_speeds(*v)), v)), v

V, W, T = 0.1, 0.5, 4.0                                       # 6 원의 공식
x, y, h = run([((V, 0, W), T)])[-1]
ex, ey = V / W * sin(W * T), V / W * (1 - cos(W * T))
assert ((x - ex) ** 2 + (y - ey) ** 2) ** 0.5 < 0.001, (x, y, ex, ey)

print("PASS: 직진 · 옆걸음 · 제자리 회전 · 바퀴 부호 · 되돌리기 · 원의 공식")
