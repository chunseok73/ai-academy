# 48권 · 10 실습 63 주행 기록: 라이다 거리와 바퀴 위치(odom)와 SLAM 위치(map)를 모아 _out/이름.npz로 저장 (Ctrl+C로 끝)
# 로봇이 0.05 m 넘게 가거나 0.05 rad 넘게 돌 때마다 한 장씩 모음 (10 실습 64, 67에서 씀)
# 사용: python3 record_run.py [이름]
import math
import signal
import sys
from pathlib import Path

import numpy as np
import rclpy
from nav_msgs.msg import Odometry
from rclpy.duration import Duration
from rclpy.signals import SignalHandlerOptions
from rclpy.time import Time
from sensor_msgs.msg import LaserScan
from tf2_ros import Buffer, TransformListener

name = sys.argv[1] if len(sys.argv) > 1 else "run"
rclpy.init(signal_handler_options=SignalHandlerOptions.NO)   # Ctrl+C를 파이썬이 받게 함 (fake_robot.py와 같음)
signal.signal(signal.SIGINT, signal.default_int_handler)
node = rclpy.create_node("record_run")
buf = Buffer()
TransformListener(buf, node)
odom = {"pose": None}
rows = {"ranges": [], "odom": [], "slam": []}


def yaw_of(q):
    return math.atan2(2 * q.w * q.z, 1 - 2 * q.z * q.z)


def on_odom(m):
    p = m.pose.pose
    odom["pose"] = (p.position.x, p.position.y, yaw_of(p.orientation))


def on_scan(m):
    if odom["pose"] is None:
        return
    o = odom["pose"]
    if rows["odom"]:
        lx, ly, lyaw = rows["odom"][-1]
        if math.hypot(o[0] - lx, o[1] - ly) < 0.05 and abs(math.remainder(o[2] - lyaw, 2 * math.pi)) < 0.05:
            return
    try:
        t = buf.lookup_transform("map", "base_footprint", Time(), Duration(seconds=0.05)).transform
        s = (t.translation.x, t.translation.y, yaw_of(t.rotation))
    except Exception:
        s = (math.nan, math.nan, math.nan)
    rows["ranges"].append(m.ranges)
    rows["odom"].append(o)
    rows["slam"].append(s)


OUT = Path(__file__).resolve().parent / "_out"


def save():
    """지금까지 모은 것을 저장 (3초마다, 끝날 때 한 번 더: 갑자기 꺼져도 남도록)"""
    if not rows["odom"]:
        return
    OUT.mkdir(exist_ok=True)
    np.savez_compressed(OUT / f"{name}.npz", ranges=np.array(rows["ranges"], np.float32),
                        odom=np.array(rows["odom"]), slam=np.array(rows["slam"]))


node.create_subscription(Odometry, "/odom", on_odom, 10)
node.create_subscription(LaserScan, "/scan", on_scan, 10)
node.create_timer(3.0, save)
try:
    while True:                      # 0.1초마다 돌아와야 Ctrl+C를 바로 처리함
        rclpy.spin_once(node, timeout_sec=0.1)
except KeyboardInterrupt:
    pass
save()
rclpy.try_shutdown()
