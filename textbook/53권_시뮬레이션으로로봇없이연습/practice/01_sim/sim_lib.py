# 53권 · 연습용 시뮬레이터(운동학 모형): 메카넘 바퀴 로봇이 속도 명령을 받아 시간 조각(dt)마다 움직이는 모습을 계산
# 물리(무게, 마찰, 미끄러짐)는 없고 "이 속도로 이만큼 시간이 지나면 어디에 있나"만 계산합니다.
from math import atan2, cos, degrees, pi, sin
import random

R = 0.0325      # 바퀴 반지름(m), M1 연습장과 같은 값
L = 0.141       # 가운데에서 앞뒤 바퀴까지 + 좌우 바퀴까지(m), M1 연습장과 같은 값


def wrap(a):
    """각도를 -pi ~ pi 사이로 (예: 190도 -> -170도)"""
    return atan2(sin(a), cos(a))


def step(pose, vx, vy, wz, dt):
    """pose = (x, y, yaw)에서 로봇 기준 속도(vx 앞, vy 왼쪽, wz 왼쪽 회전)로 dt초 움직인 뒤의 pose"""
    x, y, h = pose
    mid = h + wz * dt / 2                       # 이 조각 동안의 가운데 방향 (처음 방향만 쓰면 곡선이 어긋남)
    x += (cos(mid) * vx - sin(mid) * vy) * dt   # 로봇 기준 속도를 지도 기준으로 돌려서 더함
    y += (sin(mid) * vx + cos(mid) * vy) * dt
    return (x, y, wrap(h + wz * dt))


def run(commands, dt=0.02, pose=(0.0, 0.0, 0.0), slip=0.0, seed=None):
    """commands = [((vx, vy, wz), 초), ...]를 차례로 실행. 지나간 자리 목록을 돌려줌
    slip: 바퀴가 미끄러지는 정도. 0.05면 명령 하나마다 실제 속도가 ±5% 안에서 달라지고(바닥·바퀴 상태)
          방향도 조금 틀어짐. 한 명령 안에서는 같은 정도로 계속 미끄러진다고 봄"""
    rnd = random.Random(seed)
    path = [pose]
    for (vx, vy, wz), seconds in commands:
        k = 1 + rnd.uniform(-slip, slip)            # 속도가 몇 % 덜(더) 나오나
        g = rnd.uniform(-slip, slip) * 0.5          # 방향이 초당 몇 rad 틀어지나
        moving = any((vx, vy, wz))
        for _ in range(round(seconds / dt)):
            pose = step(pose, vx * k, vy * k, wz * k + (g if moving else 0), dt)
            path.append(pose)
    return path


def pub_rt(v, rate, times):
    """수업 명령 ros2 topic pub -r rate -t times 한 번을 ((vx, vy, wz), 초)로: 메시지 times개를 rate Hz로 보내면 times/rate초"""
    return (v, times / rate)


def wheel_speeds(vx, vy, wz):
    """로봇 속도 -> 네 바퀴 회전 속도(rad/s): 왼앞, 오른앞, 왼뒤, 오른뒤 (메카넘 바퀴)"""
    return ((vx - vy - L * wz) / R, (vx + vy + L * wz) / R,
            (vx + vy - L * wz) / R, (vx - vy + L * wz) / R)


def body_speed(w):
    """네 바퀴 회전 속도 -> 로봇 속도 (wheel_speeds를 거꾸로)"""
    lf, rf, lb, rb = w
    return ((lf + rf + lb + rb) * R / 4, (-lf + rf + lb - rb) * R / 4, (-lf + rf - lb + rb) * R / (4 * L))


def fmt(pose):
    x, y, h = pose
    return f"x={x:+.3f} m, y={y:+.3f} m, 방향={degrees(h):+.1f}도"


__all__ = ["R", "L", "pi", "wrap", "step", "run", "pub_rt", "wheel_speeds", "body_speed", "fmt"]
