# 10 실습 115 · 빈칸 채우기: 시뮬레이터의 한 조각 계산(my_step)과 바퀴 속도(my_wheels)를 직접 완성
# ____ 여섯 곳을 채운 뒤  py 115_fill_check.py  로 확인합니다.
from math import atan2, cos, sin

R = 0.0325      # 바퀴 반지름(m)
L = 0.141       # 가운데에서 앞뒤 바퀴까지 + 좌우 바퀴까지(m)


def my_step(pose, vx, vy, wz, dt):
    """pose = (x, y, yaw)에서 로봇 기준 속도로 dt초 움직인 뒤의 pose"""
    x, y, h = pose
    mid = h + ____ * dt / 2                          # (1) 이 조각 동안의 가운데 방향
    x += (cos(mid) * vx - ____ * vy) * dt            # (2) 로봇의 왼쪽(vy)이 지도에서 x로 얼마나
    y += (sin(mid) * vx + cos(mid) * ____) * dt      # (3)
    h = h + ____ * dt                                # (4) 방향은 회전 속도 × 시간만큼 바뀜
    return (x, y, atan2(sin(h), cos(h)))


def my_wheels(vx, vy, wz):
    """로봇 속도 -> 네 바퀴 회전 속도(rad/s): 왼앞, 오른앞, 왼뒤, 오른뒤"""
    lf = (vx - vy - L * wz) / R
    rf = (vx ____ vy + L * wz) / R                   # (5) 왼쪽 옆걸음에서 오른앞 바퀴는 앞으로 돎
    lb = (vx + vy - L * wz) / R
    rb = (vx - vy + L * wz) / ____                   # (6) 바퀴 둘레 속도 -> 회전 속도
    return (lf, rf, lb, rb)
