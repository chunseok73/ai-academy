# 48권 · 10 실습 63 지도 만들기 주행: 수업처럼 '벽 따라 한 바퀴 -> 물체 주변 -> 처음 자리로' 천천히 돎
# 사람이 RViz를 보며 teleop으로 조종하는 것을 흉내 내어, SLAM이 알려 주는 위치(TF map -> base_footprint)를 보며 감
# 사용: python3 drive_path.py [빠르기 배율]   (기본 1.0 = 0.15 m/s, 회전 0.4 rad/s)
import math
import sys
import time

import rclpy
from geometry_msgs.msg import Twist
from rclpy.duration import Duration
from rclpy.time import Time
from tf2_ros import Buffer, TransformListener

ROUTE = [(1.0, 0.0), (1.0, -1.25), (-1.17, -1.25), (-1.17, 1.3), (1.05, 1.3), (1.05, 0.2), (0.0, 0.0)]
speed = float(sys.argv[1]) if len(sys.argv) > 1 else 1.0
V, W = 0.15 * speed, 0.4 * speed

rclpy.init()
node = rclpy.create_node("drive_path")
pub = node.create_publisher(Twist, "/cmd_vel", 10)
buf = Buffer()
TransformListener(buf, node)


def pose():
    """SLAM이 알려 주는 지금 위치 (x, y, yaw). 아직 모르면 None"""
    try:
        t = buf.lookup_transform("map", "base_footprint", Time(), Duration(seconds=0.1)).transform
    except Exception:
        return None
    q = t.rotation
    return t.translation.x, t.translation.y, math.atan2(2 * q.w * q.z, 1 - 2 * q.z * q.z)


def send(v, w):
    m = Twist()
    m.linear.x, m.angular.z = v, w
    pub.publish(m)


def spin(sec=0.1):
    end = time.monotonic() + sec
    while time.monotonic() < end:
        rclpy.spin_once(node, timeout_sec=0.02)


t0 = time.monotonic()
while pose() is None:                                   # SLAM이 map을 알려 줄 때까지 (최대 20초)
    spin(0.2)
    if time.monotonic() - t0 > 20:
        print("SLAM 위치(map -> base_footprint)를 받지 못함")
        sys.exit(1)
print("SLAM 위치 받음, 주행 시작")
t0 = time.monotonic()
for gx, gy in ROUTE:
    while True:
        x, y, yaw = pose()
        dist = math.hypot(gx - x, gy - y)
        if dist < 0.05:
            break
        err = math.atan2(math.sin(math.atan2(gy - y, gx - x) - yaw), math.cos(math.atan2(gy - y, gx - x) - yaw))
        if abs(err) > 0.15:                             # 방향이 많이 틀리면 제자리에서 돌기
            send(0.0, math.copysign(min(W, 2.0 * abs(err) + 0.05), err))
        else:                                           # 가면서 방향 조금씩 고치기
            send(min(V, 0.6 * dist + 0.03), 1.5 * err)
        spin(0.1)
    send(0.0, 0.0)
    print(f"{time.monotonic() - t0:5.1f}초  ({gx:5.2f}, {gy:5.2f}) 도착   SLAM 위치 ({x:5.2f}, {y:5.2f})")
while True:                                             # 처음 방향(0도)으로 돌려 놓기
    x, y, yaw = pose()
    if abs(yaw) < 0.03:
        break
    send(0.0, -math.copysign(min(W, 2.0 * abs(yaw) + 0.05), yaw))
    spin(0.1)
send(0.0, 0.0)
spin(0.5)
print(f"주행 끝: {time.monotonic() - t0:.1f}초")
node.destroy_node()
rclpy.shutdown()
