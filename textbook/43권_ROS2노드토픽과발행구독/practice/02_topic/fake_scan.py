# 43권 · 10 실습 17 연습용 라이다: 로봇이 없어서 /scan 토픽을 흉내 내는 발행 노드
# 360칸(1도 간격), 1초에 10번. 가로세로 4 m 방의 가운데에 있고, 앞(0도)의 물체가 1.00 m에서 0.30 m까지 다가옴(5초마다 반복)
# 진짜 라이다처럼 못 잰 칸도 섞음: 뒤쪽은 inf(로봇 몸에 가림), 37칸마다 0.0
import math

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import LaserScan


class FakeScan(Node):
    def __init__(self):
        super().__init__("fake_lidar")
        self.pub = self.create_publisher(LaserScan, "/scan", 10)
        self.k = 0
        self.create_timer(0.1, self.tick)          # 0.1초마다 = 10 Hz

    def front(self):
        return max(0.30, 1.00 - 0.02 * (self.k % 50))

    def tick(self):
        m = LaserScan()
        m.header.stamp = self.get_clock().now().to_msg()
        m.header.frame_id = "laser_frame"
        m.angle_min = -math.pi
        m.angle_increment = 2 * math.pi / 360
        m.angle_max = m.angle_min + 359 * m.angle_increment
        m.scan_time = 0.1
        m.range_min = 0.15
        m.range_max = 12.0
        ranges = []
        for i in range(360):
            deg = i - 180                              # i번째 칸의 각도(도): -180 ~ 179, 0이 앞
            rad = math.radians(deg)
            if abs(deg) <= 2:
                r = self.front() + 0.01 * abs(deg)     # 앞의 물체
            elif abs(deg) >= 170:
                r = math.inf                           # 뒤쪽: 못 잼
            elif i % 37 == 0:
                r = 0.0                                # 가끔 못 잰 칸
            else:
                r = 2.0 / max(abs(math.cos(rad)), abs(math.sin(rad)))   # 벽까지 거리
            ranges.append(round(r, 3) if r != math.inf else r)
        m.ranges = ranges
        self.pub.publish(m)
        self.k += 1


def main():
    rclpy.init()
    node = FakeScan()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):     # Ctrl+C로 끌 때
        pass


if __name__ == "__main__":
    main()
