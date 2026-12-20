# 43권 · 10 실습 18 위치를 한 번만 발행하고 기다리는 노드 (로봇의 AMCL이 /amcl_pose를 보내는 방식을 흉내)
# QoS durability TRANSIENT_LOCAL: 마지막 메시지를 보관했다가, 나중에 연결된 구독자에게도 줌
import rclpy
from geometry_msgs.msg import PoseWithCovarianceStamped
from rclpy.executors import ExternalShutdownException
from rclpy.qos import DurabilityPolicy, QoSProfile

rclpy.init()
node = rclpy.create_node("fake_amcl")
qos = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)
pub = node.create_publisher(PoseWithCovarianceStamped, "/amcl_pose", qos)

m = PoseWithCovarianceStamped()
m.header.frame_id = "map"
m.header.stamp = node.get_clock().now().to_msg()
m.pose.pose.position.x = -0.594                   # 수업 12/01 red cube 좌표
m.pose.pose.position.y = 0.410
m.pose.pose.orientation.z = 0.728
m.pose.pose.orientation.w = 0.685
pub.publish(m)
node.get_logger().info("위치를 한 번 보냄: x=-0.594 y=0.410")
try:
    rclpy.spin(node)                              # 끝내지 않고 기다림 (보관한 메시지를 나중에 온 구독자에게 주려고)
except (KeyboardInterrupt, ExternalShutdownException):     # Ctrl+C로 끌 때
    pass
