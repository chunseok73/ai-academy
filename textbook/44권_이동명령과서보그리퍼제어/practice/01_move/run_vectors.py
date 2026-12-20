# 44권 · 10 실습 24 속도 벡터 목록 실행기 (수업 11/26 llm_control_move의 [[x, y, z, t], ...] 생각)
# 사용: python3 run_vectors.py 이름 "[[0.2, 0, 0, 5], [0, 0, 1.0, 3.14]]"
# LLM이나 사람이 만든 목록을 그대로 믿지 않고, 안전 한계를 넘으면 줄여서 실행함
import csv
import json
import math
import sys
import time
from pathlib import Path

import rclpy
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

RATE = 10
MAX_LINEAR = 1.0       # 직선 속도 한계 (수업: x ≤ 1.0)
MAX_ANGULAR = 1.5      # 회전 속도 한계 rad/s
MAX_TIME = 10.0        # 한 동작의 최대 시간 (끼어들 수 없으므로 길게 두지 않음)


def clamp(v, limit):
    return max(-limit, min(limit, v))


def main():
    name, plan = sys.argv[1], json.loads(sys.argv[2])
    rclpy.init()
    node = rclpy.create_node("run_vectors")
    pub = node.create_publisher(Twist, "/turtle1/cmd_vel", 10)
    path = []
    node.create_subscription(Pose, "/turtle1/pose", lambda p: path.append((p.x, p.y, p.theta)), 10)
    deadline = time.monotonic() + 3.0
    while time.monotonic() < deadline and (pub.get_subscription_count() == 0 or not path):
        rclpy.spin_once(node, timeout_sec=0.05)

    def send(msg, n):
        for _ in range(n):
            pub.publish(msg)
            end = time.monotonic() + 1 / RATE
            while time.monotonic() < end:
                rclpy.spin_once(node, timeout_sec=0.01)

    for x, y, z, t in plan:
        safe = [clamp(x, MAX_LINEAR), clamp(y, MAX_LINEAR), clamp(z, MAX_ANGULAR), min(max(t, 0.0), MAX_TIME)]
        note = "" if safe == [x, y, z, t] else f"  <- 한계 때문에 {safe}로 줄임"
        print(f"실행 {[x, y, z, t]}{note}")
        msg = Twist()
        msg.linear.x, msg.linear.y, msg.angular.z = map(float, safe[:3])
        send(msg, round(safe[3] * RATE))
    send(Twist(), 5)                                   # 정지

    out = Path(__file__).resolve().parent / "_out"
    out.mkdir(exist_ok=True)
    with open(out / f"{name}.csv", "w", newline="") as f:
        csv.writer(f).writerows([("x", "y", "theta")] + path)
    (x0, y0, t0), (x1, y1, t1) = path[0], path[-1]
    print(f"시작 ({x0:.2f}, {y0:.2f}) {math.degrees(t0):.0f}도 -> 끝 ({x1:.2f}, {y1:.2f}) {math.degrees(t1):.0f}도")
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
