# 51권 · 10 실습 96 빈칸 채우기: 색으로 찾기와 상자 좌표 함수
# 밑줄 빈칸 여섯 곳을 채웁니다. 확인: py 96_fill_check.py  (ROS·YOLO·Ollama 없이 Windows의 파이썬으로 됨)
import cv2
import numpy as np

PICK, P = (320, 240), 0.0008


def find_color(rgb, lo, hi):
    """RGB 그림에서 LAB 범위 안의 가장 큰 덩어리의 가운데 (x, y). 없으면 None"""
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2____)                                          # (1)
    mask = cv2.____(lab, np.array(lo), np.array(hi))                                 # (2)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None
    c = max(contours, key=cv2.____)                                              # (3)
    m = cv2.moments(c)
    return round(m["m10"] / m["____"]), round(m["m01"] / m["m00"])                       # (4)


def box_to_pixel(box, w, h):
    """수업 12/03: 0~1 비율 상자면 그림 크기를 곱하고, 픽셀이면 정수로"""
    if max(box) <= ____:                                                                 # (5)
        return [round(box[0] * w), round(box[1] * h), round(box[2] * w), round(box[3] * h)]
    return [round(v) for v in box]


def move(center):
    """가운데 점과 집기 기준점의 차이 × P (수업 12/03 linear_pid P=0.0008)"""
    return round((center[0] - PICK[0]) * P, 3), round((center[1] - PICK[____]) * P, 3)     # (6)
