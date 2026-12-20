# 43권 · 10 실습 16 정사각형 그리기 발행 노드 (수업 11/24 (15) 정사각형 그리기를 파이썬 노드로)
# 사용: python3 square_pub.py slide  ← 수업처럼 옆으로 미끄러지며 (메카넘 바퀴 로봇, linear.y 사용)
#       python3 square_pub.py turn   ← 직진 + 제자리 90도 회전 (바퀴 두 개 로봇의 방법)
import csv
import math
import sys
import time
from pathlib import Path

import rclpy
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose

RATE = 10          # 1초에 10번 보냄 (수업 -r 10)
SPEED = 1.0        # turtlesim은 칸/초 (로봇은 m/s, 수업은 0.1)
SIDE_TIME = 2.0    # 한 변을 가는 시간(초)
TURN = 0.5         # 회전 속도 rad/s (수업 angular z: 0.5)


def make(x=0.0, y=0.0, z=0.0):
    m = Twist()
    m.linear.x, m.linear.y, m.angular.z = float(x), float(y), float(z)
    return m


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "slide"
    rclpy.init()
    node = rclpy.create_node("square_pub")
    pub = node.create_publisher(Twist, "/turtle1/cmd_vel", 10)        # 발행: 속도 명령
    path = []
    node.create_subscription(Pose, "/turtle1/pose", lambda p: path.append((p.x, p.y, p.theta)), 10)   # 구독: 위치

    # 1. 받는 노드(turtlesim)가 연결될 때까지 기다림 (최대 3초, 수업 11/24 학교종 코드와 같은 생각)
    deadline = time.monotonic() + 3.0
    while time.monotonic() < deadline and pub.get_subscription_count() == 0:
        rclpy.spin_once(node, timeout_sec=0.05)
    print("받는 노드 수:", pub.get_subscription_count())

    def send(msg, seconds):
        """seconds 동안 1초에 RATE번 같은 메시지를 보냄. 사이사이 spin_once로 위치 메시지를 받음"""
        n = round(seconds * RATE)
        for _ in range(n):
            pub.publish(msg)
            end = time.monotonic() + 1 / RATE
            while time.monotonic() < end:
                rclpy.spin_once(node, timeout_sec=0.01)
        return n

    if mode == "slide":
        for x, y in [(SPEED, 0), (0, SPEED), (-SPEED, 0), (0, -SPEED)]:   # 수업: "0.1 0.0" "0.0 0.1" "-0.1 0.0" "0.0 -0.1"
            n = send(make(x, y), SIDE_TIME)
            print(f"linear x={x:+.1f} y={y:+.1f} 을 {n}번 보냄")
    else:
        for i in range(4):
            send(make(x=SPEED), SIDE_TIME)
            n = send(make(z=TURN), (math.pi / 2) / TURN)                  # 90도 = π/2 rad, 시간 = 각도 ÷ 각속도
            print(f"{i + 1}번째 변: 직진 {round(SIDE_TIME * RATE)}번, 회전 {n}번 보냄")
    send(make(), 0.3)                                                     # 정지 3번 (수업 -t 3)
    send(make(), 0.5)

    out = Path(__file__).resolve().parent / "_out"
    out.mkdir(exist_ok=True)
    with open(out / f"square_{mode}.csv", "w", newline="") as f:
        csv.writer(f).writerows([("x", "y", "theta")] + path)
    (x0, y0, t0), (x1, y1, t1) = path[0], path[-1]
    print(f"시작 ({x0:.2f}, {y0:.2f}) 방향 {math.degrees(t0):.0f}도")
    print(f"끝   ({x1:.2f}, {y1:.2f}) 방향 {math.degrees(t1):.0f}도")
    print(f"위치 기록 {len(path)}개 -> _out/square_{mode}.csv")
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
