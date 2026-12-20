# 52권 · (51권과 같음) 색으로 물체 찾기 도우미 (Windows 파이썬과 WSL ROS 노드가 함께 씀: numpy, OpenCV만 필요)
#   수업 12/07 color_detect 노드: 색 이름과 모양(rect 사각형, circle 원)을 정하면 그 색 덩어리의 가운데·크기를 알려 줌
import math

import cv2
import numpy as np

W, H = 640, 480
# LAB 범위 (L, a, b) 아래값, 위값. OpenCV는 L·a·b를 0~255로 나타냄 (a 128보다 크면 빨강 쪽, b 128보다 크면 노랑 쪽)
LAB_RANGES = {
    "red":    ((40, 165, 135), (255, 255, 190)),   # 45권 10 실습 41에서 고친 값과 같은 생각 (테두리 띠 빼기)
    "green":  ((40, 0, 135), (255, 110, 255)),
    "blue":   ((20, 120, 0), (255, 200, 105)),
    "yellow": ((80, 105, 170), (255, 165, 255)),
}
MIN_AREA = 300                                       # 이보다 작은 덩어리는 잡음으로 보고 버림


def make_scene(red_x=320, seed=51):
    """연습용 카메라 한 장 (RGB, 640×480): 벽, 바닥, 노란 테두리 띠, 빨간·파란·초록 큐브, 파란 공, 빨간 공"""
    rng = np.random.default_rng(seed)
    img = np.zeros((H, W, 3), np.float32)
    img[:140] = (225, 225, 220)                                                  # 벽
    img[140:] = np.linspace(120, 170, H - 140)[:, None, None]                    # 바닥: 가까울수록 밝게
    img[168:176] = img[392:408] = (235, 190, 40)                                 # 노란 테두리 띠 (먼 것, 가까운 것)
    img[300:360, 70:130] = (30, 60, 190)                                         # 파란 큐브
    img[205:275, red_x - 35:red_x + 35] = (200, 30, 30)                          # 빨간 큐브 (집을 물건)
    img[290:340, 500:550] = (40, 160, 60)                                        # 초록 큐브
    cv2.circle(img, (200, 420), 38, (40, 70, 200), -1)                           # 파란 공
    cv2.circle(img, (460, 200), 18, (190, 40, 40), -1)                           # 빨간 공 (작은 것)
    img *= np.linspace(0.85, 1.1, W)[None, :, None]                              # 왼쪽이 조금 어두운 조명
    img += rng.normal(0, 6, img.shape)                                           # 카메라 잡음
    return np.clip(img, 0, 255).astype(np.uint8)


def color_mask(rgb, color):
    """그 색 범위 안은 255, 밖은 0인 흑백 그림"""
    lo, hi = LAB_RANGES[color]
    lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)
    mask = cv2.inRange(lab, np.array(lo), np.array(hi))
    return cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))   # 작은 점 잡음 지우기


def color_detect(rgb, targets):
    """targets: [{"color_name": "red", "detect_type": "rect"}, ...] (수업 set_param과 같은 모양)
    돌려줌: 색마다 가장 큰 덩어리 하나 {"color", "x", "y", "width", "height", "radius", "angle"} (수업 color_info와 같은 모양)"""
    found = []
    for t in targets:
        contours, _ = cv2.findContours(color_mask(rgb, t["color_name"]), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        contours = [c for c in contours if cv2.contourArea(c) >= MIN_AREA]
        if not contours:
            continue
        c = max(contours, key=cv2.contourArea)
        info = {"color": t["color_name"], "x": 0, "y": 0, "width": 0, "height": 0, "radius": 0, "angle": 0.0}
        if t["detect_type"] == "circle":
            (x, y), r = cv2.minEnclosingCircle(c)
            info.update(x=round(x), y=round(y), radius=round(r))
        else:
            (x, y), (w, h), ang = cv2.minAreaRect(c)
            if abs(ang) > 45:                                # 기울기를 -45~45도로 (반듯한 상자를 ±90도로 알려 줄 때가 있음)
                ang, w, h = ang - math.copysign(90, ang), h, w
            info.update(x=round(x), y=round(y), width=round(w), height=round(h), angle=round(ang, 1))
        found.append(info)
    return found


def draw(rgb, infos, boxes=()):
    """찾은 것을 그린 그림 (color_detect 결과, 그리고 [(이름, x1, y1, x2, y2)] 상자)"""
    out = rgb.copy()
    for f in infos:
        if f["radius"]:
            cv2.circle(out, (f["x"], f["y"]), f["radius"], (255, 255, 255), 2)
        else:
            pts = cv2.boxPoints(((f["x"], f["y"]), (f["width"], f["height"]), f["angle"])).astype(np.int32)
            cv2.polylines(out, [pts], True, (255, 255, 255), 2)
        cv2.drawMarker(out, (f["x"], f["y"]), (255, 255, 255), cv2.MARKER_CROSS, 12, 2)
    for name, x1, y1, x2, y2 in boxes:
        cv2.rectangle(out, (int(x1), int(y1)), (int(x2), int(y2)), (255, 255, 0), 2)
    return out
