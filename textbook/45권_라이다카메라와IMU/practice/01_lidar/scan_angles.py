# 45권 · 10 실습 35 빔 번호와 각도, 방향별 거리, 가장 가까운 물체 (수업 11/24 nearest를 넓힘)
import math

import rclpy
from sensor_msgs.msg import LaserScan

rclpy.init()
node = rclpy.create_node("scan_angles")
got = []
node.create_subscription(LaserScan, "/scan", got.append, 10)
while not got:
    rclpy.spin_once(node, timeout_sec=0.1)
m = got[0]
n = len(m.ranges)
print(f"빔 {n}개, angle_min {m.angle_min:.4f} rad({math.degrees(m.angle_min):.1f}도), "
      f"angle_max {m.angle_max:.4f} rad({math.degrees(m.angle_max):.1f}도), "
      f"angle_increment {m.angle_increment:.5f} rad({math.degrees(m.angle_increment):.2f}도)")


def angle_of(i):
    """빔 번호 -> 각도(도)"""
    return math.degrees(m.angle_min + i * m.angle_increment)


def index_of(deg):
    """각도(도) -> 빔 번호. 한 바퀴를 넘으면 처음으로 (% n)"""
    return round((math.radians(deg) - m.angle_min) / m.angle_increment) % n


for name, deg in [("앞", 0), ("왼쪽 앞", 45), ("왼쪽", 90), ("뒤", 180), ("오른쪽", -90)]:
    i = index_of(deg)
    print(f"{name:4s} {deg:4d}도 -> 번호 {i:3d} (그 번호의 각도 {angle_of(i):6.1f}도)  거리 {m.ranges[i]:.2f} m")

n_inf = sum(math.isinf(r) for r in m.ranges)
n_zero = sum(r == 0.0 for r in m.ranges)
valid = [(r, i) for i, r in enumerate(m.ranges) if m.range_min < r < m.range_max]   # 수업 nearest의 거르기
print(f"못 잰 값: inf {n_inf}개, 0.0 {n_zero}개 -> 쓸 수 있는 값 {len(valid)}개")
r, i = min(valid)
print(f"가장 가까운 물체: {r:.2f} m, 번호 {i}, 각도 {angle_of(i):.0f}도")
print(f"거르지 않고 min(ranges)를 하면: {min(m.ranges)}")
node.destroy_node()
rclpy.shutdown()
