# 45권 · 10 실습 45 해답: 기울기 알림 노드 (들어가는 값 15도, 나오는 값 10도)
import math

import rclpy
from rclpy.executors import ExternalShutdownException
from sensor_msgs.msg import Imu
from std_msgs.msg import Float32

WARN_ON, WARN_OFF = 15.0, 10.0

rclpy.init()
node = rclpy.create_node("my_tilt_alarm")
pub = node.create_publisher(Float32, "/study_tilt", 10)
state = {"warn": False}


def on_imu(m):
    a = m.linear_acceleration
    tilt = math.degrees(math.atan2(math.hypot(a.x, a.y), a.z))
    pub.publish(Float32(data=float(tilt)))
    if not state["warn"] and tilt > WARN_ON:
        state["warn"] = True
        print(f"경고: 기울기 {tilt:.1f}도")
    elif state["warn"] and tilt < WARN_OFF:
        state["warn"] = False
        print(f"정상: 기울기 {tilt:.1f}도")


node.create_subscription(Imu, "/study_imu", on_imu, 10)
try:
    rclpy.spin(node)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
