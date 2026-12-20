# 44권 · 10 실습 22 속도 명령 하나를 정한 시간만큼 보내고, 거북이가 얼마나 움직였는지 재는 노드
# 사용: python3 move_once.py X Y Z T   (linear.x, linear.y, angular.z, 보낼 시간 초)
# 수업 11/24의 "ros2 topic pub -r 10 -t 횟수 /cmd_vel ... && 정지 -t 3" 을 파이썬으로 하고, 앞뒤 위치를 비교
import math
import sys
import time

import rclpy
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

RATE = 10                                             # 1초에 10번 (수업 -r 10)


def main():
    x, y, z, t = (float(a) for a in sys.argv[1:5])
    rclpy.init()
    node = rclpy.create_node("move_once")
    pub = node.create_publisher(Twist, "/turtle1/cmd_vel", 10)
    pose = []
    node.create_subscription(Pose, "/turtle1/pose", lambda p: pose.append(p), 10)

    deadline = time.monotonic() + 3.0                 # 받는 노드와 위치 메시지를 기다림
    while time.monotonic() < deadline and (pub.get_subscription_count() == 0 or not pose):
        rclpy.spin_once(node, timeout_sec=0.05)
    p0 = pose[-1]

    def send(msg, n):
        for _ in range(n):
            pub.publish(msg)
            end = time.monotonic() + 1 / RATE
            while time.monotonic() < end:
                rclpy.spin_once(node, timeout_sec=0.01)

    go = Twist()
    go.linear.x, go.linear.y, go.angular.z = x, y, z
    n = round(t * RATE)
    send(go, n)
    send(Twist(), 3)                                  # 정지 3번 (수업 -t 3)
    send(Twist(), 2)                                  # 멈춘 뒤의 위치를 받으려고 조금 더 기다림
    p1 = pose[-1]

    dx, dy = p1.x - p0.x, p1.y - p0.y
    turn = math.degrees(math.atan2(math.sin(p1.theta - p0.theta), math.cos(p1.theta - p0.theta)))
    print(f"명령 x={x:+.2f} y={y:+.2f} z={z:+.2f} 을 {t:.1f}초({n}번) -> "
          f"이동 dx={dx:+.2f} dy={dy:+.2f} (거리 {math.hypot(dx, dy):.2f}), "
          f"방향 {math.degrees(p0.theta):.0f}도 -> {math.degrees(p1.theta):.0f}도 (회전 {turn:+.0f}도)")
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
