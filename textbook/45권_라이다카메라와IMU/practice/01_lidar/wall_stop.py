# 45권 · 10 실습 38 앞이 막히기 전에 서기: 라이다의 앞쪽 거리로 속도를 정함
# 사용: python3 wall_stop.py 이름
import csv
import math
import sys
import time
from pathlib import Path

import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from sensor_msgs.msg import LaserScan

STOP = 0.35          # 앞 거리가 이 값 이하면 멈춤 (m, 라이다=로봇 중심에서)
SLOW = 0.80          # 이 거리부터 속도를 줄임
MAX_V = 0.25         # 가장 빠른 속도 (m/s)
MIN_V = 0.05         # 멈추기 전 가장 느린 속도 (0에 너무 가까우면 영영 도착하지 못함)
HALF = 20            # 앞쪽 부채꼴: 0도 ±20도

name = sys.argv[1]
rclpy.init()
node = rclpy.create_node("wall_stop")
pub = node.create_publisher(Twist, "/cmd_vel", 10)
state = {"front": None}
path = []


def on_scan(m):
    vals = []
    for i, r in enumerate(m.ranges):
        a = m.angle_min + i * m.angle_increment
        if abs(math.atan2(math.sin(a), math.cos(a))) <= math.radians(HALF) and m.range_min < r < m.range_max:
            vals.append(r)
    state["front"] = min(vals) if vals else math.inf     # 못 잰 값(inf, 0.0)은 빼고


def on_odom(o):
    path.append((o.pose.pose.position.x, o.pose.pose.position.y))


node.create_subscription(LaserScan, "/scan", on_scan, 1)  # 늘 최신 스캔만 (10 실습 37)
node.create_subscription(Odometry, "/odom", on_odom, 10)
while state["front"] is None or not path:
    rclpy.spin_once(node, timeout_sec=0.1)
print(f"출발: 위치 ({path[-1][0]:.2f}, {path[-1][1]:.2f}), 앞 {state['front']:.2f} m")

t0 = last = time.monotonic()
while time.monotonic() - t0 < 20:
    rclpy.spin_once(node, timeout_sec=0.1)
    front = state["front"]
    cmd = Twist()
    if front <= STOP:
        pub.publish(cmd)
        break
    cmd.linear.x = max(MIN_V, MAX_V * min(1.0, (front - STOP) / (SLOW - STOP)))   # 가까울수록 천천히
    pub.publish(cmd)
    if time.monotonic() - last >= 1.0:
        last = time.monotonic()
        print(f"{last - t0:4.1f}초  앞 {front:.2f} m  속도 {cmd.linear.x:.2f} m/s")
for _ in range(5):
    pub.publish(Twist())
    rclpy.spin_once(node, timeout_sec=0.1)
x, y = path[-1]
print(f"멈춤 {time.monotonic() - t0:.1f}초: 앞 {state['front']:.2f} m, 위치 ({x:.2f}, {y:.2f})")

out = Path(__file__).resolve().parent / "_out"
out.mkdir(exist_ok=True)
with open(out / f"stop_{name}.csv", "w", newline="") as f:
    csv.writer(f).writerows([("x", "y")] + path)
node.destroy_node()
rclpy.shutdown()
