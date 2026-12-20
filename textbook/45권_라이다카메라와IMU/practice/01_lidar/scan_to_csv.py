# 45권 · 10 실습 36 스캔 하나와 로봇 위치를 파일로 저장 (그림은 Windows에서)
import csv
import math
from pathlib import Path

import rclpy
from nav_msgs.msg import Odometry
from sensor_msgs.msg import LaserScan

rclpy.init()
node = rclpy.create_node("scan_to_csv")
scans, odoms = [], []
node.create_subscription(LaserScan, "/scan", scans.append, 10)
node.create_subscription(Odometry, "/odom", odoms.append, 10)
while not scans or not odoms:
    rclpy.spin_once(node, timeout_sec=0.1)
m, p = scans[-1], odoms[-1].pose.pose
yaw = 2 * math.atan2(p.orientation.z, p.orientation.w)

out = Path(__file__).resolve().parent / "_out"
out.mkdir(exist_ok=True)
with open(out / "scan.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["robot_x", "robot_y", "robot_yaw"])
    w.writerow([p.position.x, p.position.y, yaw])
    w.writerow(["i", "angle", "range"])
    for i, r in enumerate(m.ranges):
        w.writerow([i, m.angle_min + i * m.angle_increment, r])
print(f"로봇 ({p.position.x:.2f}, {p.position.y:.2f}) {math.degrees(yaw):.0f}도, 빔 {len(m.ranges)}개 -> _out/scan.csv")
node.destroy_node()
rclpy.shutdown()
