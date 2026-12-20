# 52권 · (49권과 같음) 연습용 로봇 (48권과 같음): 진짜 위치는 world/arena(수업 경기장)에서 움직이고 /scan, /odom, TF odom -> base_footprint를 알림
# 49권에서는 바퀴 계산 오차가 없는 것을 기본으로 씀. 진짜 위치를 /study_true_pose로도 알림 (연습용이라 알 수 있음, 10 실습 76)
# 파라미터: x, y, yaw(처음 위치 m, 방향 도), odom_scale, odom_yaw_bias, out(기록 이름)
import csv
import math
import signal
from pathlib import Path

import numpy as np
import rclpy
from geometry_msgs.msg import Pose2D, TransformStamped, Twist
from nav_msgs.msg import Odometry
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from sensor_msgs.msg import LaserScan
from tf2_ros import StaticTransformBroadcaster, TransformBroadcaster

from map_tools import load_map

N = 360
ANGLES = -math.pi + np.arange(N) * (2 * math.pi / N)
RANGE_MIN, RANGE_MAX = 0.12, 12.0
STEPS = np.arange(0.01, 6.0, 0.01)
RADIUS = 0.13
HOLD = 0.5
OUT = Path(__file__).resolve().parent / "_out"


def quat(yaw):
    return 0.0, 0.0, math.sin(yaw / 2), math.cos(yaw / 2)


class FakeRobot(Node):
    def __init__(self):
        super().__init__("fake_robot")
        self.x = self.declare_parameter("x", 0.0).value
        self.y = self.declare_parameter("y", 0.0).value
        self.yaw = math.radians(self.declare_parameter("yaw", 0.0).value)
        self.scale = self.declare_parameter("odom_scale", 1.0).value
        self.bias = self.declare_parameter("odom_yaw_bias", 0.0).value
        self.out = self.declare_parameter("out", "robot").value
        self.ox_, self.oy_, self.oyaw = 0.0, 0.0, 0.0          # 바퀴로 계산한 위치 (odom, 처음 자리가 0)
        self.start = (self.x, self.y, self.yaw)
        img, state, info = load_map()
        self.occ, self.res = state == 100, info["resolution"]
        self.mx, self.my = info["origin"][0], info["origin"][1]
        self.cmd, self.cmd_time = Twist(), -1e9
        self.rng = np.random.default_rng()
        self.bumped = False
        self.path = []
        self.scan_pub = self.create_publisher(LaserScan, "/scan", 10)
        self.odom_pub = self.create_publisher(Odometry, "/odom", 10)
        self.true_pub = self.create_publisher(Pose2D, "/study_true_pose", 10)
        self.tf = TransformBroadcaster(self)
        st = TransformStamped()                                  # 로봇 중심에서 라이다까지: 위로 0.1 m (고정)
        st.header.stamp = self.get_clock().now().to_msg()
        st.header.frame_id, st.child_frame_id = "base_footprint", "laser_frame"
        st.transform.translation.z = 0.1
        st.transform.rotation.w = 1.0
        self.static_tf = StaticTransformBroadcaster(self)
        self.static_tf.sendTransform(st)
        self.create_subscription(Twist, "/cmd_vel", self.on_cmd, 10)
        self.create_timer(0.1, self.publish_scan)
        self.create_timer(0.05, self.move)
        self.create_timer(3.0, self.save)                        # 기록은 3초마다 저장 (갑자기 꺼져도 남도록)
        self.get_logger().info(f"연습용 로봇 준비: 위치 ({self.x:.2f}, {self.y:.2f}), 방향 {math.degrees(self.yaw):.0f}도, "
                               f"바퀴 거리 배율 {self.scale}, 회전 치우침 {self.bias} rad/s")

    def now(self):
        return self.get_clock().now().nanoseconds / 1e9

    def wall(self, x, y):
        h, w = self.occ.shape
        c = int(math.floor((x - self.mx) / self.res))
        r = h - 1 - int(math.floor((y - self.my) / self.res))
        return not (0 <= r < h and 0 <= c < w) or bool(self.occ[r, c])

    def on_cmd(self, msg):
        self.cmd, self.cmd_time = msg, self.now()

    def move(self):
        dt = 0.05
        c = self.cmd if self.now() - self.cmd_time < HOLD else Twist()
        vx, wz = c.linear.x, c.angular.z
        nx = self.x + vx * math.cos(self.yaw) * dt
        ny = self.y + vx * math.sin(self.yaw) * dt
        ring = [(nx + RADIUS * math.cos(a), ny + RADIUS * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 16, endpoint=False)]
        if any(self.wall(px, py) for px, py in ring):
            if not self.bumped:
                self.get_logger().warn("부딪힘: 벽이나 물체에 닿아 더 가지 않음")
            self.bumped, vx = True, 0.0
        else:
            self.x, self.y, self.bumped = nx, ny, False
        self.yaw = math.atan2(math.sin(self.yaw + wz * dt), math.cos(self.yaw + wz * dt))
        # 바퀴 계산(odom): 거리는 odom_scale배, 회전은 odom_yaw_bias만큼 더 돈 것으로 잘못 계산 (움직일 때만)
        moving = abs(vx) > 1e-6 or abs(wz) > 1e-6
        self.oyaw += wz * dt + (self.bias * dt if moving else 0.0)
        self.ox_ += vx * self.scale * math.cos(self.oyaw) * dt
        self.oy_ += vx * self.scale * math.sin(self.oyaw) * dt
        stamp = self.get_clock().now().to_msg()
        o = Odometry()
        o.header.stamp = stamp
        o.header.frame_id, o.child_frame_id = "odom", "base_footprint"
        o.pose.pose.position.x, o.pose.pose.position.y = self.ox_, self.oy_
        _, _, o.pose.pose.orientation.z, o.pose.pose.orientation.w = quat(self.oyaw)
        o.twist.twist = c
        self.odom_pub.publish(o)
        t = TransformStamped()
        t.header.stamp = stamp
        t.header.frame_id, t.child_frame_id = "odom", "base_footprint"
        t.transform.translation.x, t.transform.translation.y = self.ox_, self.oy_
        _, _, t.transform.rotation.z, t.transform.rotation.w = quat(self.oyaw)
        self.tf.sendTransform(t)
        self.true_pub.publish(Pose2D(x=self.x, y=self.y, theta=self.yaw))
        if moving or not self.path:
            self.path.append((round(self.now(), 2), round(self.x, 4), round(self.y, 4), round(self.yaw, 4),
                              round(self.ox_, 4), round(self.oy_, 4), round(self.oyaw, 4)))

    def publish_scan(self):
        h, w = self.occ.shape
        a = self.yaw + ANGLES
        xs = self.x + np.outer(np.cos(a), STEPS)
        ys = self.y + np.outer(np.sin(a), STEPS)
        cols = np.floor((xs - self.mx) / self.res).astype(int)
        rows = h - 1 - np.floor((ys - self.my) / self.res).astype(int)
        inside = (cols >= 0) & (cols < w) & (rows >= 0) & (rows < h)
        hit = np.zeros(inside.shape, bool)
        hit[inside] = self.occ[rows[inside], cols[inside]]
        d = np.where(hit.any(axis=1), STEPS[hit.argmax(axis=1)], np.inf)
        d = d + self.rng.normal(0, 0.005, N)
        i = np.arange(N)
        d[i % 45 == 7] = np.inf
        d[i % 60 == 13] = 0.0
        m = LaserScan()
        m.header.stamp = self.get_clock().now().to_msg()
        m.header.frame_id = "laser_frame"
        m.angle_min, m.angle_max = float(ANGLES[0]), float(ANGLES[-1])
        m.angle_increment = 2 * math.pi / N
        m.scan_time, m.time_increment = 0.1, 0.1 / N
        m.range_min, m.range_max = RANGE_MIN, RANGE_MAX
        m.ranges = [float(v) for v in d]
        self.scan_pub.publish(m)

    def save(self):
        OUT.mkdir(exist_ok=True)
        with open(OUT / f"{self.out}_path.csv", "w", newline="") as f:
            w = csv.writer(f)
            w.writerow(["t", "x", "y", "yaw", "odom_x", "odom_y", "odom_yaw"])
            w.writerows(self.path)


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)   # Ctrl+C를 파이썬이 받게 함: ROS가 먼저 꺼지지 않아 기록을 저장할 수 있음
    signal.signal(signal.SIGINT, signal.default_int_handler)     # 뒤에서(&) 켜도 Ctrl+C 신호를 받게 함
    node = FakeRobot()
    try:
        while True:                  # 0.1초마다 돌아와야 Ctrl+C를 바로 처리함
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    node.save()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
