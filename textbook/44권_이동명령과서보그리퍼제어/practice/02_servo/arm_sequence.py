# 44권 · 10 실습 30 파이썬으로 팔 동작 순서 만들기 (수업 11/24 (8) 베이스 흔들기, (9) 그리퍼 집기)
# 수업은 셸 for 문 + sleep 1 이었음. 여기서는 지금 위치(/study_arm/state)를 보고 도착한 뒤 다음 명령을 보냄
import csv
import time
from pathlib import Path

import rclpy
from study_servo_msgs.msg import ServoPosition, ServosPosition

rclpy.init()
node = rclpy.create_node("arm_sequence")
pub = node.create_publisher(ServosPosition, "/study_arm/set_position", 10)
now = {}
log = []                                              # 그래프용 (시각, 베이스, 그리퍼)
t_start = time.monotonic()


def on_state(msg):
    now.update({p.id: p.position for p in msg.position})
    log.append((round(time.monotonic() - t_start, 2), now[1], now[10]))


node.create_subscription(ServosPosition, "/study_arm/state", on_state, 10)
while pub.get_subscription_count() == 0 or not now:  # 팔이 연결되고 위치가 올 때까지
    rclpy.spin_once(node, timeout_sec=0.05)


def move(targets, duration, timeout=5.0):
    """targets = {번호: 위치}. 보내고, 모두 ±3 안에 들어올 때까지 기다림. 걸린 시간을 돌려줌"""
    msg = ServosPosition(duration=float(duration),
                         position=[ServoPosition(id=i, position=p) for i, p in targets.items()])
    pub.publish(msg)
    t0 = time.monotonic()
    while time.monotonic() - t0 < timeout:
        rclpy.spin_once(node, timeout_sec=0.05)
        if all(abs(now[i] - p) <= 3 for i, p in targets.items()):
            break
    return time.monotonic() - t0


for p in [400, 600, 400, 600, 500]:                   # (8) 베이스 좌우 흔들기
    print(f"베이스 -> {p}: {move({1: p}, 0.8):.2f}초")
for g in [200, 600, 200]:                             # (9) 그리퍼 열기 > 닫기 > 열기
    print(f"그리퍼 -> {g}: {move({10: g}, 0.5):.2f}초")

out = Path(__file__).resolve().parent / "_out"
out.mkdir(exist_ok=True)
with open(out / "arm.csv", "w", newline="") as f:
    csv.writer(f).writerows([("t", "base", "gripper")] + log)
print("기록", len(log), "개 -> _out/arm.csv")
node.destroy_node()
rclpy.shutdown()
