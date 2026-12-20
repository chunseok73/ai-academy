# 47권 · 10 실습 56 배터리 전압 보기: mV -> V, 잡음 줄이기(평균), 대략의 남은 양, 낮으면 경고
# 사용: python3 battery_watch.py 받을_개수
import csv
import sys
from collections import deque
from pathlib import Path

import rclpy
from std_msgs.msg import UInt16

EMPTY_V, FULL_V = 6.4, 8.4    # 가정: 리튬 이온 2셀(완충 8.4 V). 로봇 설명서로 확인할 것
LOW_V = 7.0                   # 이 아래면 경고 (가정)
N_AVG = 10                    # 최근 10개 평균

count = int(sys.argv[1]) if len(sys.argv) > 1 else 40
rclpy.init()
node = rclpy.create_node("battery_watch")
recent = deque(maxlen=N_AVG)
rows = []
state = {"low": False}


def on_battery(msg):
    mv = msg.data
    recent.append(mv)
    avg_v = sum(recent) / len(recent) / 1000
    pct = min(max((avg_v - EMPTY_V) / (FULL_V - EMPTY_V) * 100, 0), 100)
    rows.append((len(rows), mv, round(avg_v, 4)))
    if len(rows) % 5 == 1:
        print(f"{len(rows):3d}번째  받은 값 {mv} mV = {mv / 1000:.3f} V   평균 {avg_v:.3f} V   약 {pct:.0f}%")
    if not state["low"] and avg_v < LOW_V:
        state["low"] = True
        print(f"{len(rows):3d}번째  경고: 평균 {avg_v:.3f} V, {LOW_V} V보다 낮음 -> 충전하세요")


node.create_subscription(UInt16, "/study_board/battery", on_battery, 10)
while len(rows) < count:
    rclpy.spin_once(node, timeout_sec=0.5)
out = Path(__file__).resolve().parent / "_out"
out.mkdir(exist_ok=True)
with open(out / "battery.csv", "w", newline="") as f:
    csv.writer(f).writerows([("i", "mv", "avg_v")] + rows)
node.destroy_node()
rclpy.shutdown()
