# 49권 · 10 실습 73 좌표 재기: tf2_echo map base_footprint를 읽다가 값이 멈추면 수업 기록 틀로 출력 (수업 11/27 (3) 1)~2))
# 사용: python3 measure_pose.py 이름     -> _out/positions.json에 "이름": [x, y, 0.0, 0.0, yaw(도)]로 더함
import json
import math
import sys
import time
from pathlib import Path

import rclpy
from rclpy.duration import Duration
from rclpy.time import Time
from tf2_ros import Buffer, TransformListener

name = sys.argv[1] if len(sys.argv) > 1 else "here"
rclpy.init()
node = rclpy.create_node("measure_pose")
buf = Buffer()
TransformListener(buf, node)
samples = []
t0 = time.monotonic()
while time.monotonic() - t0 < 15:
    rclpy.spin_once(node, timeout_sec=0.1)
    try:
        t = buf.lookup_transform("map", "base_footprint", Time(), Duration(seconds=0.1)).transform
    except Exception:
        continue
    q = t.rotation
    samples.append((t.translation.x, t.translation.y, math.degrees(math.atan2(2 * q.w * q.z, 1 - 2 * q.z * q.z)), q.z, q.w))
    last = samples[-10:]                                     # 최근 1초(10번)가 거의 같으면 멈춘 것
    if len(last) == 10 and max(math.dist(a[:2], last[-1][:2]) for a in last) < 0.002 and max(abs(a[2] - last[-1][2]) for a in last) < 0.2:
        break
x, y, yaw, qz, qw = samples[-1]
print(f"- Translation: [{x:.3f}, {y:.3f}, 0.000]")
print(f"- Rotation: in Quaternion (xyzw) [0.000, 0.000, {qz:.3f}, {qw:.3f}]")
print(f"- Rotation: in RPY (degree) [0.000, -0.000, {yaw:.3f}]")
record = [round(x, 3), round(y, 3), 0.0, 0.0, round(yaw, 1)]
print(f'"{name}": {json.dumps(record)},')
out = Path(__file__).resolve().parent / "_out"
out.mkdir(exist_ok=True)
f = out / "positions.json"
data = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
data[name] = record
f.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
node.destroy_node()
rclpy.shutdown()
