# 48권 · 10 실습 69 해답: 지도 계산 함수
# 밑줄 빈칸 다섯 곳을 채웁니다. 확인: py 69_fill_check.py  (ROS 없이 Windows의 파이썬으로도 됨)
import math


def map_size(width, height, resolution):
    """칸 수 -> 실제 크기 (m, m), 소수 둘째 자리"""
    return round(width * resolution, 2), round(height * resolution, 2)                 # (1)


def world_to_cell(x, y, origin, resolution, height):
    """지도 좌표 (m) -> 그림의 (행, 열). 그림의 행은 위에서부터 세고, origin은 그림 왼쪽 아래 모서리"""
    col = int(math.floor((x - origin[0]) / resolution))
    row = height - 1 - int(math.floor((y - origin[1]) / resolution))               # (2)
    return row, col


def cell_to_world(row, col, origin, resolution, height):
    """그림의 (행, 열) -> 그 칸 가운데의 지도 좌표 (m), 소수 셋째 자리"""
    x = origin[0] + (col + 0.5) * resolution                                     # (3)
    y = origin[1] + (height - 1 - row + 0.5) * resolution
    return round(x, 3), round(y, 3)


def cell_state(value, occupied_thresh=0.65, free_thresh=0.25):
    """pgm 칸 값(0~255) -> '벽', '빈 곳', '모름' (negate 0일 때: 어두울수록 벽일 확률이 높음)"""
    p = (255 - value) / 255                                                      # (4)
    if p > occupied_thresh:
        return "벽"
    if p < free_thresh:                                                                  # (5)
        return "빈 곳"
    return "모름"
