# 49권 · 10 실습 78 해답: 좌표 파일의 여러 곳을 차례로 돌기
# 사용: python3 my_patrol.py 좌표파일.json 이름1 이름2 ...
import json
import math
import sys

import rclpy
from action_msgs.msg import GoalStatus
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient

positions = json.loads(open(sys.argv[1], encoding="utf-8").read())
names = sys.argv[2:]
rclpy.init()
node = rclpy.create_node("my_patrol")
client = ActionClient(node, NavigateToPose, "/navigate_to_pose")
client.wait_for_server(timeout_sec=10)


def go(rec):
    goal = NavigateToPose.Goal()
    goal.pose.header.frame_id = "map"
    goal.pose.pose.position.x, goal.pose.pose.position.y = float(rec[0]), float(rec[1])
    half = math.radians(rec[4]) / 2
    goal.pose.pose.orientation.z, goal.pose.pose.orientation.w = math.sin(half), math.cos(half)
    fut = client.send_goal_async(goal)
    rclpy.spin_until_future_complete(node, fut)
    handle = fut.result()
    if not handle.accepted:
        return GoalStatus.STATUS_ABORTED
    res = handle.get_result_async()
    rclpy.spin_until_future_complete(node, res)
    return res.result().status


done = 0
for name in names:
    if name not in positions:
        print(f"없음: {name}")
        continue
    if go(positions[name]) == GoalStatus.STATUS_SUCCEEDED:
        done += 1
        print(f"도착: {name}")
    else:
        print(f"실패: {name}")
print(f"완료 {done}/{len(names)}")
node.destroy_node()
rclpy.shutdown()
