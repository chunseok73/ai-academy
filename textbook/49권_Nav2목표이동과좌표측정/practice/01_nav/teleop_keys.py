# 49권 · 10 실습 73 키보드 조종 흉내: 수업 teleop_key_control처럼 w(앞) s(뒤) a(왼쪽 돌기) d(오른쪽 돌기)를 정해진 초만큼 누름
# 사용: python3 teleop_keys.py d:3.14 w:7 a:3.14 w:2.5      (키:누른 초, 끝나면 k(멈춤))
# 속도: 앞뒤 0.1 m/s, 돌기 0.5 rad/s (수업 "z를 6~7번 눌러 속도 줄이기"처럼 느리게)
import sys
import time

import rclpy
from geometry_msgs.msg import Twist

KEYS = {"w": (0.1, 0.0), "s": (-0.1, 0.0), "a": (0.0, 0.5), "d": (0.0, -0.5), "k": (0.0, 0.0)}
rclpy.init()
node = rclpy.create_node("teleop_keys")
pub = node.create_publisher(Twist, "/cmd_vel", 10)
time.sleep(0.5)
for item in sys.argv[1:]:
    key, sec = item.split(":")
    v, w = KEYS[key]
    print(f"{key} {float(sec):.2f}초  (앞뒤 {v} m/s, 돌기 {w} rad/s)")
    end = time.monotonic() + float(sec)
    while time.monotonic() < end:
        m = Twist()
        m.linear.x, m.angular.z = v, w
        pub.publish(m)
        time.sleep(0.05)
pub.publish(Twist())
print("k  멈춤")
time.sleep(0.5)
node.destroy_node()
rclpy.shutdown()
