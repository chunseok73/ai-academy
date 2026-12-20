# 45권 · 10 실습 42 연습용 IMU: 로봇을 손으로 기울였다가 돌리는 16초 동작을 되풀이
# 알림 /study_imu (sensor_msgs/Imu, 1초에 50번). 수업 로봇은 /imu
#  0~3초 가만히 | 3~5초 앞으로 0 -> 20도 숙임 | 5~7초 20도 | 7~9초 다시 0도 | 9~10초 가만히
#  10~14초 제자리에서 왼쪽으로 0.5 rad/s 회전 | 14~16초 가만히
# 한 자세로 두려면: python3 fake_imu.py --ros-args -p pose:=flat (평평) / tilt20 (20도 숙임) / turn (회전 중)
import math
import time

import numpy as np
import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import Imu

G = 9.81                 # 중력 가속도 m/s²
GYRO_BIAS = 0.01         # 자이로 z의 작은 치우침 rad/s (적분하면 쌓임)


def pitch_at(t):
    """t초의 숙인 각도(rad)와 숙이는 빠르기(rad/s)"""
    k = math.radians(20) / 2                         # 2초에 20도
    if 3 <= t < 5:
        return k * (t - 3), k
    if 5 <= t < 7:
        return 2 * k, 0.0
    if 7 <= t < 9:
        return 2 * k - k * (t - 7), -k
    return 0.0, 0.0


class FakeImu(Node):
    def __init__(self):
        super().__init__("fake_imu")
        self.pub = self.create_publisher(Imu, "/study_imu", 10)
        self.rng = np.random.default_rng()
        self.pose = self.declare_parameter("pose", "cycle").value
        self.t0 = time.monotonic()
        self.create_timer(0.02, self.tick)
        self.get_logger().info(f"연습용 IMU 준비: 1초에 50번, 자세 {self.pose}")

    def tick(self):
        t = {"flat": 1.0, "tilt20": 6.0, "turn": 12.0}.get(self.pose, (time.monotonic() - self.t0) % 16)   # 고정 자세는 그 순간에 멈춤
        pitch, pitch_rate = pitch_at(t)
        yaw_rate = 0.5 if 10 <= t < 14 else 0.0
        a_noise = self.rng.normal(0, 0.05, 3)
        g_noise = self.rng.normal(0, 0.005, 3)
        m = Imu()
        m.header.stamp = self.get_clock().now().to_msg()
        m.header.frame_id = "imu_link"
        # 가속도계는 중력의 반대 방향(위)을 잼: 평평하면 z = +9.81
        # 앞으로 숙이면(y축 둘레 + 회전) 앞쪽(x) 축이 아래를 향해 x가 -9.81 × sin(각도)
        m.linear_acceleration.x = -G * math.sin(pitch) + a_noise[0]
        m.linear_acceleration.y = a_noise[1]
        m.linear_acceleration.z = G * math.cos(pitch) + a_noise[2]
        m.angular_velocity.x = g_noise[0]
        m.angular_velocity.y = pitch_rate + g_noise[1]
        m.angular_velocity.z = yaw_rate + GYRO_BIAS + g_noise[2]
        m.orientation_covariance[0] = -1.0           # 방향(orientation)은 계산하지 않음을 알림 (ROS 약속)
        self.pub.publish(m)


def main():
    rclpy.init()
    node = FakeImu()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
