# 10 실습 108 · 시간 조각(dt)의 크기: 같은 명령을 큰 조각과 작은 조각으로 계산해 정답과 비교
from math import cos, sin
from sim_lib import step

V, W, T = 0.1, 0.5, 4.0          # 0.1 m/s로 가며 0.5 rad/s로 왼쪽으로 돌기를 4초

# 정답: 일정한 속도로 돌면 원을 그림. 반지름 V/W = 0.2 m
exact = (V / W * sin(W * T), V / W * (1 - cos(W * T)))
print(f"정답(원의 공식)         x={exact[0]:.4f}, y={exact[1]:.4f}")


def first_heading(pose, vx, vy, wz, dt):
    """조각을 시작할 때의 방향만 쓰는 방법 (가장 단순한 계산)"""
    x, y, h = pose
    return (x + cos(h) * vx * dt, y + sin(h) * vx * dt, h + wz * dt)


for name, f in (("처음 방향만", first_heading), ("가운데 방향(sim_lib)", step)):
    for dt in (1.0, 0.5, 0.1, 0.02):
        pose = (0.0, 0.0, 0.0)
        for _ in range(round(T / dt)):
            pose = f(pose, V, 0, W, dt)
        err = ((pose[0] - exact[0]) ** 2 + (pose[1] - exact[1]) ** 2) ** 0.5
        print(f"{name:12} dt={dt:<4}  {round(T / dt):4}번 계산  x={pose[0]:.4f}, y={pose[1]:.4f}  오차 {err * 1000:6.2f} mm")
