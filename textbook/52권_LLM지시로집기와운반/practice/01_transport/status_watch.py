# 52권 · (49권 10 실습 74와 같음) 목표 상태 지켜보기: /navigate_to_pose/_action/status가 바뀔 때마다 한 줄 (수업 12/03 "2=이동 중, 4=도착, 5=취소, 6=실패")
import rclpy
from action_msgs.msg import GoalStatusArray
from rclpy.qos import DurabilityPolicy, QoSProfile

NAMES = {1: "받음", 2: "이동 중", 3: "취소 중", 4: "도착", 5: "취소", 6: "실패"}
rclpy.init()
node = rclpy.create_node("status_watch")
seen = {}


def on_status(msg):
    for s in msg.status_list:
        gid = bytes(s.goal_info.goal_id.uuid).hex()[:6]
        if seen.get(gid) != s.status:
            seen[gid] = s.status
            print(f"목표 {gid}…  status {s.status} = {NAMES.get(s.status, '?')}", flush=True)


node.create_subscription(GoalStatusArray, "/navigate_to_pose/_action/status", on_status,
                         QoSProfile(depth=10, durability=DurabilityPolicy.TRANSIENT_LOCAL))
try:
    rclpy.spin(node)
except Exception:
    pass
