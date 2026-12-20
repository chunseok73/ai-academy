# 45권 · 10 실습 37 주기 재기, 처리가 느릴 때 생기는 일
# 사용: python3 period.py measure        (간격 재기)
#       python3 period.py slow 10        (콜백이 0.3초 걸리고, 받는 줄 길이 depth 10)
import math
import statistics
import sys
import time

import rclpy
from rclpy.time import Time
from sensor_msgs.msg import LaserScan

mode = sys.argv[1]
depth = int(sys.argv[2]) if len(sys.argv) > 2 else 10
rclpy.init()
node = rclpy.create_node("period")
arrive, stamps, ages = [], [], []


def on_scan(m):
    age = (node.get_clock().now() - Time.from_msg(m.header.stamp)).nanoseconds / 1e9   # 보낸 뒤 지난 시간
    arrive.append(time.monotonic())
    stamps.append(Time.from_msg(m.header.stamp).nanoseconds / 1e9)
    ages.append(age)
    if len(arrive) == 1:
        on_scan.first = m
    if mode == "slow":
        time.sleep(0.3)                                  # 무거운 처리 흉내 (지도 만들기, 사람 찾기 등)


node.create_subscription(LaserScan, "/scan", on_scan, depth)
count = 31 if mode == "measure" else 20
while len(arrive) < count:
    rclpy.spin_once(node, timeout_sec=0.5)

if mode == "measure":
    gaps = [b - a for a, b in zip(arrive, arrive[1:])]
    sgaps = [b - a for a, b in zip(stamps, stamps[1:])]
    m = on_scan.first
    print(f"받은 간격(이 노드의 시계) {len(gaps)}개: 평균 {statistics.mean(gaps):.3f}초, "
          f"가장 짧게 {min(gaps):.3f}초, 가장 길게 {max(gaps):.3f}초 -> 1초에 {1 / statistics.mean(gaps):.1f}번")
    print(f"보낸 시각(header.stamp)의 간격: 평균 {statistics.mean(sgaps):.3f}초")
    print(f"scan_time {m.scan_time:.3f}초, time_increment {m.time_increment * 1000:.4f} ms × 빔 {len(m.ranges)}개 "
          f"= {m.time_increment * len(m.ranges):.3f}초")
    print(f"받는 데 걸린 시간(보낸 뒤 받을 때까지) 평균 {statistics.mean(ages) * 1000:.1f} ms")
else:
    took = arrive[-1] - arrive[0]
    sent = round((stamps[-1] - stamps[0]) / 0.1)
    print(f"depth {depth}: {took:.1f}초 동안 {len(arrive) - 1}개 처리, 그동안 보낸 스캔 약 {sent}개 -> 약 {sent - (len(arrive) - 1)}개 건너뜀")
    print("  스캔의 나이(보낸 뒤 처리 시작까지): 처음 " + ", ".join(f"{a:.2f}" for a in ages[:3])
          + f" ... 마지막 10개 평균 {statistics.mean(ages[-10:]):.2f}초")
node.destroy_node()
rclpy.shutdown()
