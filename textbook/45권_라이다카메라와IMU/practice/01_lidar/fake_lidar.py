# 45권 · 10 실습 34 연습용 라이다 로봇: 수업 11/30 지도(map_01) 안에 로봇을 두고 라이다를 흉내 냄
# 알림 /scan (LaserScan, 1초에 10번), /odom (Odometry, 1초에 20번)   받음 /cmd_vel (Twist)
# 사용: python3 fake_lidar.py --ros-args -p x:=0.6 -p y:=-0.1 -p yaw:=90.0   (처음 위치 m, 방향 도)
import math

import numpy as np
import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import LaserScan

from map_tools import load_map

N = 360                                   # 한 바퀴에 잰 거리 수 (빔 수)
ANGLES = -math.pi + np.arange(N) * (2 * math.pi / N)   # 빔마다의 각도: 뒤(-180도)에서 시작해 시계 반대 방향으로
RANGE_MIN, RANGE_MAX = 0.12, 12.0         # 잴 수 있는 거리 (m)
STEPS = np.arange(0.01, 6.0, 0.01)        # 빛을 1 cm씩 따라가 벽을 찾음 (이 방은 작아서 6 m까지만)
RADIUS = 0.13                             # 로봇 반지름 (벽에 닿으면 더 못 감)
HOLD = 0.5                                # 마지막 속도 명령을 유지하는 시간 (초)


class FakeLidarRobot(Node):
    def __init__(self):
        super().__init__("fake_lidar_robot")
        self.x = self.declare_parameter("x", 0.0).value
        self.y = self.declare_parameter("y", 0.0).value
        self.yaw = math.radians(self.declare_parameter("yaw", 0.0).value)
        self.img, self.occ, self.res, self.ox, self.oy = load_map()
        self.cmd, self.cmd_time = Twist(), -1e9
        self.rng = np.random.default_rng()
        self.bumped = False
        self.scan_pub = self.create_publisher(LaserScan, "/scan", 10)
        self.odom_pub = self.create_publisher(Odometry, "/odom", 10)
        self.create_subscription(Twist, "/cmd_vel", self.on_cmd, 10)
        self.create_timer(0.1, self.publish_scan)           # 10 Hz = 한 바퀴 0.1초 (수업 hz 9.9)
        self.create_timer(0.05, self.move)                  # 20 Hz로 위치 갱신
        self.get_logger().info(f"연습용 라이다 로봇 준비: 위치 ({self.x:.2f}, {self.y:.2f}), "
                               f"방향 {math.degrees(self.yaw):.0f}도, 지도 map_01")

    def now(self):
        return self.get_clock().now().nanoseconds / 1e9

    def wall(self, x, y):
        """(x, y) m가 벽 칸이거나 지도 밖이면 True"""
        h, w = self.occ.shape
        c = int(math.floor((x - self.ox) / self.res))
        r = h - 1 - int(math.floor((y - self.oy) / self.res))
        return not (0 <= r < h and 0 <= c < w) or bool(self.occ[r, c])

    def on_cmd(self, msg):
        self.cmd, self.cmd_time = msg, self.now()

    def move(self):
        dt = 0.05
        c = self.cmd if self.now() - self.cmd_time < HOLD else Twist()
        vx, vy, wz = c.linear.x, c.linear.y, c.angular.z
        nx = self.x + (vx * math.cos(self.yaw) - vy * math.sin(self.yaw)) * dt   # 로봇 기준 속도 -> 지도 기준 (44권 10 실습 23)
        ny = self.y + (vx * math.sin(self.yaw) + vy * math.cos(self.yaw)) * dt
        ring = [(nx + RADIUS * math.cos(a), ny + RADIUS * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
        if any(self.wall(px, py) for px, py in ring):
            if not self.bumped:
                self.get_logger().warn("부딪힘: 벽이나 물체에 닿아 더 가지 않음")
            self.bumped = True
        else:
            self.x, self.y, self.bumped = nx, ny, False
        self.yaw = math.atan2(math.sin(self.yaw + wz * dt), math.cos(self.yaw + wz * dt))
        o = Odometry()
        o.header.stamp = self.get_clock().now().to_msg()
        o.header.frame_id, o.child_frame_id = "odom", "base_footprint"
        o.pose.pose.position.x, o.pose.pose.position.y = self.x, self.y
        o.pose.pose.orientation.z, o.pose.pose.orientation.w = math.sin(self.yaw / 2), math.cos(self.yaw / 2)
        o.twist.twist = c
        self.odom_pub.publish(o)

    def publish_scan(self):
        h, w = self.occ.shape
        a = self.yaw + ANGLES
        xs = self.x + np.outer(np.cos(a), STEPS)           # 빔마다 1 cm 간격의 점들 (360 × 599)
        ys = self.y + np.outer(np.sin(a), STEPS)
        cols = np.floor((xs - self.ox) / self.res).astype(int)
        rows = h - 1 - np.floor((ys - self.oy) / self.res).astype(int)
        inside = (cols >= 0) & (cols < w) & (rows >= 0) & (rows < h)
        hit = np.zeros(inside.shape, bool)
        hit[inside] = self.occ[rows[inside], cols[inside]]
        d = np.where(hit.any(axis=1), STEPS[hit.argmax(axis=1)], np.inf)   # 처음 닿은 벽까지의 거리
        d = d + self.rng.normal(0, 0.005, N)                # 측정 잡음 (약 ±1 cm)
        i = np.arange(N)
        d[i % 45 == 7] = np.inf                             # 빛이 돌아오지 않은 빔 (검은 물체, 유리 흉내)
        d[i % 60 == 13] = 0.0                               # 잴 수 없었던 빔 (0으로 알리는 라이다도 있음)
        m = LaserScan()
        m.header.stamp = self.get_clock().now().to_msg()
        m.header.frame_id = "laser_frame"
        m.angle_min = float(ANGLES[0])
        m.angle_max = float(ANGLES[-1])
        m.angle_increment = 2 * math.pi / N
        m.scan_time = 0.1                                   # 한 바퀴 도는 시간
        m.time_increment = 0.1 / N                          # 빔 사이의 시간
        m.range_min, m.range_max = RANGE_MIN, RANGE_MAX
        m.ranges = [float(v) for v in d]
        self.scan_pub.publish(m)


def main():
    rclpy.init()
    node = FakeLidarRobot()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
