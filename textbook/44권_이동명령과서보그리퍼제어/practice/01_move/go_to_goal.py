# 44권 · 10 실습 26 목표 좌표로 가기: 위치를 다시 재면서 속도를 정함 (Nav2의 생각을 아주 작게)
# 시간 × 속도로 정한 이동(10 실습 24)은 오차가 쌓이지만, 이 노드는 매번 남은 거리와 방향을 보고 고침
# 사용: python3 go_to_goal.py "red cube" "red box" origin
import csv
import math
import sys
import time
from pathlib import Path

import rclpy
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

from goals import GOALS   # 수업 position_dict와 같은 모양의 좌표 목록
POS_TOL = 0.05         # 이 거리 안이면 도착 (칸)
YAW_TOL = 2.0          # 이 각도 안이면 방향 맞음 (도)
MAX_LINEAR, MAX_ANGULAR = 1.0, 1.5


def wrap(a):
    """각도를 -π ~ π로"""
    return math.atan2(math.sin(a), math.cos(a))


def clamp(v, limit):
    return max(-limit, min(limit, v))


def main():
    names = sys.argv[1:] or ["red cube", "origin"]
    rclpy.init()
    node = rclpy.create_node("go_to_goal")
    pub = node.create_publisher(Twist, "/turtle1/cmd_vel", 10)
    pose, path = [], []

    def on_pose(p):
        pose[:] = [p]
        path.append((p.x, p.y))

    node.create_subscription(Pose, "/turtle1/pose", on_pose, 10)
    deadline = time.monotonic() + 3.0
    while time.monotonic() < deadline and (pub.get_subscription_count() == 0 or not pose):
        rclpy.spin_once(node, timeout_sec=0.05)

    for name in names:
        gx, gy, _, _, gyaw = GOALS[name]
        start = time.monotonic()
        while time.monotonic() - start < 20:                        # 한 목표에 최대 20초
            rclpy.spin_once(node, timeout_sec=0.05)
            p = pose[0]
            dist = math.hypot(gx - p.x, gy - p.y)
            cmd = Twist()
            if dist > POS_TOL:                                       # 1단계: 목표 쪽으로
                err = wrap(math.atan2(gy - p.y, gx - p.x) - p.theta)
                cmd.angular.z = clamp(4.0 * err, MAX_ANGULAR)
                if abs(err) < 0.3:                                   # 거의 바라볼 때만 앞으로
                    cmd.linear.x = clamp(1.5 * dist, MAX_LINEAR)
            else:                                                    # 2단계: 도착한 자리에서 방향 맞추기
                err = wrap(math.radians(gyaw) - p.theta)
                if abs(math.degrees(err)) < YAW_TOL:
                    break
                cmd.angular.z = clamp(3.0 * err, MAX_ANGULAR)
            pub.publish(cmd)
        pub.publish(Twist())
        for _ in range(5):
            rclpy.spin_once(node, timeout_sec=0.05)
        p = pose[0]
        print(f"{name:10s} 도착 {time.monotonic() - start:4.1f}초: 위치 ({p.x:.2f}, {p.y:.2f}) 목표 ({gx}, {gy}) "
              f"오차 {math.hypot(gx - p.x, gy - p.y):.3f}칸, 방향 {math.degrees(p.theta):.1f}도 (목표 {gyaw}도)")

    out = Path(__file__).resolve().parent / "_out"
    out.mkdir(exist_ok=True)
    with open(out / "goal_path.csv", "w", newline="") as f:
        csv.writer(f).writerows([("x", "y")] + path)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
