# 45권 · 10 실습 43 IMU 값을 17초 동안 기록
import csv
import time
from pathlib import Path

import rclpy
from rclpy.time import Time
from sensor_msgs.msg import Imu

rclpy.init()
node = rclpy.create_node("imu_record")
rows = []


def on_imu(m):
    a, g = m.linear_acceleration, m.angular_velocity
    rows.append((Time.from_msg(m.header.stamp).nanoseconds / 1e9, a.x, a.y, a.z, g.x, g.y, g.z))


node.create_subscription(Imu, "/study_imu", on_imu, 50)
t0 = time.monotonic()
while time.monotonic() - t0 < 17:
    rclpy.spin_once(node, timeout_sec=0.1)
start = rows[0][0]
out = Path(__file__).resolve().parent / "_out"
out.mkdir(exist_ok=True)
with open(out / "imu.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["t", "ax", "ay", "az", "gx", "gy", "gz"])
    w.writerows([(round(r[0] - start, 3), *(round(v, 4) for v in r[1:])) for r in rows])
print(f"{len(rows)}개 기록 ({len(rows) / (rows[-1][0] - start):.1f}개/초) -> _out/imu.csv")
node.destroy_node()
rclpy.shutdown()
