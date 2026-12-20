# 43권 · 10 실습 20 해답: 직진 1초 후 정지 (수업 11/24 (3) 직진 후 정지를 파이썬 발행 노드로)
# 밑줄 빈칸 다섯 곳을 채웁니다. Ubuntu 창(터미널 2)에서 turtlesim을 켜 두고 python3 20_fill_stop.py 로 실행
# 확인: Windows에서 py 20_fill_check.py
import time

import rclpy
from geometry_msgs.msg import Twist                     # (1) 속도 명령 메시지 형식

RATE = 10                                              # 1초에 10번


def main():
    rclpy.init()
    node = rclpy.create_node("fill_stop")
    pub = node.create_publisher(Twist, "/turtle1/cmd_vel", 10)     # (2) 거북이 속도 명령 토픽 이름
    deadline = time.monotonic() + 3.0                  # 받는 노드가 연결될 때까지 최대 3초
    while time.monotonic() < deadline and pub.get_subscription_count() == 0:
        rclpy.spin_once(node, timeout_sec=0.05)

    go = Twist()
    go.linear.x = 1.0                                    # (3) 앞으로 가는 속도가 들어가는 칸
    for _ in range(RATE):                              # (4) 1초 동안 (RATE를 써서)
        pub.publish(go)
        time.sleep(1 / RATE)

    stop = Twist()                                        # (5) 모든 값이 0인 메시지
    for _ in range(3):                                 # 정지 3번 (수업 -t 3)
        pub.publish(stop)
        time.sleep(1 / RATE)
    print("직진 1초 후 정지를 보냄")
    node.destroy_node()
    rclpy.shutdown()


if __name__ == "__main__":
    main()
