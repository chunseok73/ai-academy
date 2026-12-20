# 43권 · 10 실습 17 가장 가까운 물체 거리 (수업 11/24 라이다 테스트 (3)의 코드를 파일로)
# 수업 코드는 Ctrl+C까지 계속 출력. 교재 실행이 끝나도록 "몇 번만 받기"(명령줄 숫자)만 더함
import sys

import rclpy
from sensor_msgs.msg import LaserScan

LIMIT = int(sys.argv[1]) if len(sys.argv) > 1 else 0    # 0이면 수업처럼 끝없이
count = 0

rclpy.init(); n = rclpy.create_node('nearest')
def cb(m):
    global count
    v = [r for r in m.ranges if m.range_min < r < m.range_max]
    if v: print(f"가장 가까운 거리: {min(v):.2f} m")
    count += 1
n.create_subscription(LaserScan, '/scan', cb, 10)
try:
    while rclpy.ok() and (LIMIT == 0 or count < LIMIT):
        rclpy.spin_once(n)
except KeyboardInterrupt:
    pass
