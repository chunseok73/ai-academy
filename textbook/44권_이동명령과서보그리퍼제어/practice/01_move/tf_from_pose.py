# 44권 · 10 실습 25 거북이 위치(/turtle1/pose)를 TF(map -> base_footprint)로 알리는 노드
# 실제 로봇은 위치 추정(AMCL)과 바퀴 기록(odom)이 이 일을 함. 그래서 수업의 tf2_echo map base_footprint 를 여기서도 쓸 수 있음
import math

import rclpy
from geometry_msgs.msg import TransformStamped
from rclpy.executors import ExternalShutdownException
from tf2_ros import TransformBroadcaster
from turtlesim.msg import Pose


def main():
    rclpy.init()
    node = rclpy.create_node("turtle_tf")
    tf = TransformBroadcaster(node)

    def on_pose(p):
        t = TransformStamped()
        t.header.stamp = node.get_clock().now().to_msg()
        t.header.frame_id = "map"                     # 기준 좌표계 (지도)
        t.child_frame_id = "base_footprint"           # 로봇 바닥 중심
        t.transform.translation.x = p.x
        t.transform.translation.y = p.y
        t.transform.rotation.z = math.sin(p.theta / 2)
        t.transform.rotation.w = math.cos(p.theta / 2)
        tf.sendTransform(t)

    node.create_subscription(Pose, "/turtle1/pose", on_pose, 10)
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
