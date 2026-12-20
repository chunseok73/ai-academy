# 43권 · 10 실습 21 해답: 가장 가까운 물체의 거리와 각도 (수업 nearest.py에 칸 번호와 각도를 더함)
import math

import rclpy
from sensor_msgs.msg import LaserScan

LIMIT = 5        # 메시지 5개를 출력하면 끝
STOP = 0.5       # 이보다 가까우면 멈춤! (m)
count = 0


def cb(m):
    global count
    best = None                                       # (거리, 칸 번호)
    for i, r in enumerate(m.ranges):
        if m.range_min < r < m.range_max and (best is None or r < best[0]):
            best = (r, i)
    if best is None:
        return
    r, i = best
    deg = round(math.degrees(m.angle_min + i * m.angle_increment), 1) + 0.0   # + 0.0: -0.0을 0.0으로
    line = f"가장 가까운 거리: {r:.2f} m, 각도: {deg:.1f}도"
    if r < STOP:
        line += " → 멈춤!"
    print(line)
    count += 1


rclpy.init()
node = rclpy.create_node("my_scan_watch")
node.create_subscription(LaserScan, "/scan", cb, 10)
try:
    while rclpy.ok() and count < LIMIT:
        rclpy.spin_once(node)
except KeyboardInterrupt:
    pass
node.destroy_node()
rclpy.shutdown()
