# 43권 · 10 실습 18 지금 위치 읽기 (수업 12/02 soo_pose_now.py 첫 번째 판)
# 바꾼 점: 3초 안에 못 받으면 끝냄, 명령줄에 volatile 을 주면 QoS를 보통(VOLATILE)으로 바꿔 비교
import math
import sys
import time

import rclpy
from geometry_msgs.msg import PoseWithCovarianceStamped
from rclpy.qos import DurabilityPolicy, QoSProfile

durability = DurabilityPolicy.VOLATILE if "volatile" in sys.argv else DurabilityPolicy.TRANSIENT_LOCAL
rclpy.init()
node = rclpy.create_node("pose_now")
qos = QoSProfile(depth=1, durability=durability)
got = []


def callback(msg):
    p = msg.pose.pose
    q = p.orientation
    yaw = math.atan2(2 * (q.w * q.z + q.x * q.y), 1 - 2 * (q.y * q.y + q.z * q.z))   # 쿼터니언 -> 방향(rad)
    print("\n[position_dict 용]")
    print(f"[{p.position.x:.2f}, {p.position.y:.2f}, 0.0, 0.0, {math.degrees(yaw):.1f}]")
    print("[/nav_goal 용 — 이 줄 통째로 복사]")
    print(f"ros2 topic pub --once /nav_goal geometry_msgs/msg/PoseStamped "
          f"\"{{header: {{frame_id: map}}, pose: {{position: {{x: {p.position.x:.2f}, y: {p.position.y:.2f}}}, "
          f"orientation: {{z: {math.sin(yaw / 2):.4f}, w: {math.cos(yaw / 2):.4f}}}}}}}\"")
    got.append(msg)


node.create_subscription(PoseWithCovarianceStamped, "/amcl_pose", callback, qos)
print("QoS durability:", durability.name)
end = time.monotonic() + 3.0
while time.monotonic() < end and not got:
    rclpy.spin_once(node, timeout_sec=0.1)
if not got:
    print("3초 동안 받은 메시지 없음")
