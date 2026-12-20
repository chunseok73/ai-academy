# 45권 · 10 실습 44 빈칸 채우기: 스캔 계산 함수 (각도, 번호, 거르기, 부채꼴, 좌표)
# 밑줄 빈칸 다섯 곳을 채웁니다. 확인: py 44_fill_check.py  (ROS 없이 Windows의 파이썬으로도 됨)
import math


def angle_of(i, angle_min, increment):
    """빔 번호 -> 각도(rad)"""
    return angle_min + i * ____                                          # (1)


def index_of(deg, angle_min, increment, n):
    """각도(도) -> 빔 번호, 한 바퀴를 넘으면 처음으로"""
    return round((math.radians(deg) - angle_min) / increment) % ____     # (2)


def valid(r, range_min, range_max):
    """쓸 수 있는 거리인가 (inf, 0.0, 범위 밖은 False)"""
    return range_min < r ____ range_max                                  # (3) 비교 기호


def sector_min(ranges, center_deg, half_deg, angle_min, increment, range_min, range_max):
    """center_deg ± half_deg 부채꼴 안의 가장 가까운 거리. 쓸 값이 없으면 무한대"""
    vals = []
    for i, r in enumerate(ranges):
        a = angle_of(i, angle_min, increment) - math.radians(center_deg)
        if abs(math.atan2(math.sin(a), math.cos(a))) <= math.radians(half_deg) and valid(r, range_min, range_max):
            vals.append(r)
    return min(vals) if vals else math.____                              # (4)


def to_xy(r, angle):
    """(거리, 각도) -> 로봇 기준 (x 앞, y 왼쪽)"""
    return r * math.cos(angle), r * math.____(angle)                     # (5)
