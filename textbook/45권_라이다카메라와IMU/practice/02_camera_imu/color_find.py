# 45권 · 10 실습 41 색으로 물체 찾기: 수업 12/03 lab_config.yaml의 red 범위(원래 값과 고친 값) 비교
from pathlib import Path

import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from sensor_msgs.msg import Image

RANGES = {                                        # LAB의 (L, a, b) 아래값, 위값 (OpenCV는 0~255로 나타냄)
    "원래 값": ((79, 135, 135), (255, 255, 255)),
    "고친 값": ((79, 165, 135), (255, 255, 190)),  # 수업 12/03: a 아래 135 -> 165, b 위 255 -> 190
}
PICK = (320, 240)                                 # 수업 12/03에 고친 집기 기준점(화면 픽셀)

rclpy.init()
node = rclpy.create_node("color_find")
got = []
node.create_subscription(Image, "/study_cam/rgb0/image", got.append, 10)
while not got:
    rclpy.spin_once(node, timeout_sec=0.1)
rgb = CvBridge().imgmsg_to_cv2(got[0], desired_encoding="rgb8")
lab = cv2.cvtColor(rgb, cv2.COLOR_RGB2LAB)
ry, rx = np.argwhere((rgb == (200, 30, 30)).all(axis=2))[0]     # 빨간 큐브의 한 픽셀 (연습용 카메라의 빨강)
for name, (x, y) in [("빨간 큐브", (rx, ry)), ("테두리 띠", (320, 400)), ("파란 큐브", (115, 330)), ("바닥", (320, 330))]:
    print(f"{name} 픽셀의 RGB {tuple(int(v) for v in rgb[y, x])} -> LAB {tuple(int(v) for v in lab[y, x])}")

out = Path(__file__).resolve().parent / "_out"
out.mkdir(exist_ok=True)
cv2.imwrite(str(out / "frame.png"), cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))
for i, (name, (lo, hi)) in enumerate(RANGES.items()):
    mask = cv2.inRange(lab, np.array(lo), np.array(hi))     # 범위 안 255, 밖 0
    cv2.imwrite(str(out / f"mask{i}.png"), mask)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    print(f"--- {name} L {lo[0]}~{hi[0]}, a {lo[1]}~{hi[1]}, b {lo[2]}~{hi[2]}: 덩어리 {len(contours)}개")
    for c in sorted(contours, key=cv2.contourArea, reverse=True)[:3]:
        x, y, w, h = cv2.boundingRect(c)
        mo = cv2.moments(c)
        cx, cy = int(mo["m10"] / mo["m00"]), int(mo["m01"] / mo["m00"])
        print(f"  넓이 {cv2.contourArea(c):7.0f}px  상자 {w}×{h}  중심 ({cx}, {cy})")
    big = max(contours, key=cv2.contourArea)
    mo = cv2.moments(big)
    cx, cy = int(mo["m10"] / mo["m00"]), int(mo["m01"] / mo["m00"])
    print(f"  가장 큰 덩어리를 물체로 보면 중심 ({cx}, {cy}), 기준점과의 차이 x {cx - PICK[0]:+d}, y {cy - PICK[1]:+d}")
    for p in (0.0015, 0.0008):                             # 수업 12/03 linear_pid P 원래 값과 고친 값
        print(f"    P {p}: x 차이 × P = {(cx - PICK[0]) * p:+.3f}, y 차이 × P = {(cy - PICK[1]) * p:+.3f}")
node.destroy_node()
rclpy.shutdown()
