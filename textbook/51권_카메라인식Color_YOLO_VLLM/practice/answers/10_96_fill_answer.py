# 51권 · 10 실습 96 해답
import cv2
import numpy as np

PICK, P = (320, 240), 0.0008


def find_color(rgb, lo, hi):
    """RGB 그림에서 LAB 범위 안의 가장 큰 덩어리의 가운데 (x, y). 없으면 None"""
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)                                          # (1)
    mask = cv2.inRange(lab, np.array(lo), np.array(hi))                                 # (2)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None
    c = max(contours, key=cv2.contourArea)                                              # (3)
    m = cv2.moments(c)
    return round(m["m10"] / m["m00"]), round(m["m01"] / m["m00"])                       # (4)


def box_to_pixel(box, w, h):
    """수업 12/03: 0~1 비율 상자면 그림 크기를 곱하고, 픽셀이면 정수로"""
    if max(box) <= 1.0:                                                                 # (5)
        return [round(box[0] * w), round(box[1] * h), round(box[2] * w), round(box[3] * h)]
    return [round(v) for v in box]


def move(center):
    """가운데 점과 집기 기준점의 차이 × P (수업 12/03 linear_pid P=0.0008)"""
    return round((center[0] - PICK[0]) * P, 3), round((center[1] - PICK[1]) * P, 3)     # (6)
