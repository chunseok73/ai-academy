# 49권 · 10 실습 75 파이썬으로 여러 곳 차례로 가기 (수업 11/30 검증 순서, 12/01 운반 작업의 position_dict와 move(이름))
# 사용: python3 nav_tour.py 이름1 이름2 ...   (_out/positions.json과 아래 POSITIONS에서 좌표를 찾음)
import json
import math
import sys
import time
from pathlib import Path

import rclpy
from action_msgs.msg import GoalStatus
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient

POSITIONS = {"blue box": [0.57, 0.2, 0.0, 0.0, 90.0]}         # 다른 팀이 재어 준 좌표라고 생각 (수업 기록 틀)
f = Path(__file__).resolve().parent / "_out" / "positions.json"
if f.exists():
    POSITIONS.update(json.loads(f.read_text(encoding="utf-8")))
NAMES = {GoalStatus.STATUS_SUCCEEDED: "SUCCEEDED", GoalStatus.STATUS_ABORTED: "ABORTED", GoalStatus.STATUS_CANCELED: "CANCELED"}

rclpy.init()
node = rclpy.create_node("nav_tour")
client = ActionClient(node, NavigateToPose, "/navigate_to_pose")
client.wait_for_server(timeout_sec=10)


def go(rec):
    """목표 하나를 보내고 끝날 때까지 기다림 -> (상태 이름, 걸린 초)"""
    goal = NavigateToPose.Goal()
    goal.pose.header.frame_id = "map"
    goal.pose.pose.position.x, goal.pose.pose.position.y = float(rec[0]), float(rec[1])
    h = math.radians(rec[4]) / 2
    goal.pose.pose.orientation.z, goal.pose.pose.orientation.w = math.sin(h), math.cos(h)
    t0 = time.monotonic()
    fut = client.send_goal_async(goal)
    rclpy.spin_until_future_complete(node, fut)
    handle = fut.result()
    if not handle.accepted:
        return "REJECTED", 0.0
    res = handle.get_result_async()
    rclpy.spin_until_future_complete(node, res)
    return NAMES.get(res.result().status, str(res.result().status)), time.monotonic() - t0


for name in sys.argv[1:]:
    rec = POSITIONS[name]
    status, sec = go(rec)
    print(f"{name:11s} {rec}  -> {status} ({sec:.1f}초)")
node.destroy_node()
rclpy.shutdown()
