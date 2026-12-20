# 49권 · 10 실습 76 잘 안 될 때: 물체 안, 경기장 밖, 도중 취소, 2D Pose Estimate가 틀렸을 때
import math
import time

import rclpy
from action_msgs.msg import GoalStatus
from geometry_msgs.msg import Pose2D, PoseWithCovarianceStamped
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient

NAMES = {GoalStatus.STATUS_SUCCEEDED: "SUCCEEDED", GoalStatus.STATUS_ABORTED: "ABORTED", GoalStatus.STATUS_CANCELED: "CANCELED"}
rclpy.init()
node = rclpy.create_node("nav_cases")
client = ActionClient(node, NavigateToPose, "/navigate_to_pose")
init_pub = node.create_publisher(PoseWithCovarianceStamped, "/initialpose", 10)
true = {}
node.create_subscription(Pose2D, "/study_true_pose", lambda m: true.update(x=m.x, y=m.y), 10)
client.wait_for_server(timeout_sec=10)


def spin(sec):
    end = time.monotonic() + sec
    while time.monotonic() < end:
        rclpy.spin_once(node, timeout_sec=0.05)


def estimate(x, y):
    m = PoseWithCovarianceStamped()
    m.header.frame_id = "map"
    m.pose.pose.position.x, m.pose.pose.position.y, m.pose.pose.orientation.w = x, y, 1.0
    for _ in range(3):
        init_pub.publish(m)
        spin(0.3)


def go(x, y, cancel_after=None):
    goal = NavigateToPose.Goal()
    goal.pose.header.frame_id = "map"
    goal.pose.pose.position.x, goal.pose.pose.position.y, goal.pose.pose.orientation.w = x, y, 1.0
    t0 = time.monotonic()
    fut = client.send_goal_async(goal)
    rclpy.spin_until_future_complete(node, fut)
    handle = fut.result()
    res = handle.get_result_async()
    if cancel_after:
        spin(cancel_after)
        handle.cancel_goal_async()
    rclpy.spin_until_future_complete(node, res)
    spin(0.3)
    return NAMES.get(res.result().status, "?"), time.monotonic() - t0


estimate(0.0, 0.0)
print("1) 물체 안 (0.65, -0.70)          ->", "%s (%.1f초)" % go(0.65, -0.70))
print("2) 물체 바로 옆 (0.40, -0.70)      ->", "%s (%.1f초)" % go(0.40, -0.70))
print("3) 경기장 밖 (-2.0, 0.0)           ->", "%s (%.1f초)" % go(-2.0, 0.0))
print("4) (0.9, 1.3)로 가다 2초 뒤 취소   ->", "%s (%.1f초)" % go(0.9, 1.3, cancel_after=2.0))
print(f"   멈춘 진짜 위치 ({true['x']:.2f}, {true['y']:.2f})")
go(0.0, 0.0)
print(f"5) 진짜는 ({true['x']:.2f}, {true['y']:.2f})인데 2D Pose Estimate를 (0.30, 0.00)으로 잘못 줌")
estimate(0.30, 0.0)
st, sec = go(0.0, 0.0)
print(f"   (0.0, 0.0)으로 보냄 -> {st} ({sec:.1f}초), 그런데 진짜 위치 ({true['x']:.2f}, {true['y']:.2f})")
node.destroy_node()
rclpy.shutdown()
