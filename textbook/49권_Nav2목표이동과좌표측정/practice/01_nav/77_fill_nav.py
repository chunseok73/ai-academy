# 49권 · 10 실습 77 빈칸 채우기: 좌표 기록과 send_goal 계산
# 밑줄 빈칸 다섯 곳을 채웁니다. 확인: py 77_fill_check.py  (ROS 없이 Windows의 파이썬으로도 됨)
import math


def yaw_to_zw(yaw_deg):
    """방향(도) -> 쿼터니언 z, w (소수 넷째 자리). 바닥에서 도는 로봇은 x, y가 0"""
    half = math.radians(yaw_deg) / ____                                       # (1)
    return round(math.sin(half), 4), round(math.cos(half), 4)


def zw_to_yaw(z, w):
    """쿼터니언 z, w -> 방향(도), 소수 첫째 자리"""
    return round(math.degrees(2 * math.atan2(z, ____)), 1)                    # (2)


def record(name, x, y, yaw_deg):
    """tf2_echo로 읽은 값 -> 수업 기록 틀 한 줄  "이름": [x, y, 0.0, 0.0, yaw],"""
    return f'"{name}": [{round(x, 3)}, {round(y, 3)}, 0.0, 0.0, {round(yaw_deg, ____)}],'   # (3)


def angle_diff(a, b):
    """두 방향(도)의 차이 -180~180 (179도와 -179도는 2도 차이)"""
    d = (a - b) % ____                                                        # (4)
    return d - 360 if d > 180 else d


def close_enough(rec, now, xy_tol=0.05, yaw_tol=5.0):
    """도착 확인: 기록 [x, y, 0, 0, yaw]와 지금 [x, y, yaw]가 ±5 cm, ±5도 안인가 (수업 11/27 기준)"""
    dist = math.hypot(rec[0] - now[0], rec[1] - now[1])
    return dist <= xy_tol and abs(angle_diff(rec[4], now[____])) <= yaw_tol   # (5)
