# 45권 · 10 실습 39 영상이 1초에 몇 장 오는지 QoS를 바꿔 가며 세기
# 사용: python3 cam_rate.py reliable   또는   python3 cam_rate.py best_effort
import sys
import time

import rclpy
from rclpy.qos import QoSProfile, ReliabilityPolicy
from sensor_msgs.msg import Image

kind = sys.argv[1]
qos = QoSProfile(depth=10, reliability=ReliabilityPolicy.RELIABLE if kind == "reliable" else ReliabilityPolicy.BEST_EFFORT)
rclpy.init()
node = rclpy.create_node("cam_rate")
count = {"rgb0": 0, "depth0": 0}
for key, topic in (("rgb0", "/study_cam/rgb0/image"), ("depth0", "/study_cam/depth0/image_raw")):
    node.create_subscription(Image, topic, lambda m, k=key: count.__setitem__(k, count[k] + 1), qos, raw=True)  # raw: 풀지 않고 세기만
t0 = time.monotonic()
while time.monotonic() - t0 < 4:
    rclpy.spin_once(node, timeout_sec=0.1)
print(f"{kind:11s}: " + ", ".join(f"{k} {v / 4:.1f}장/초" for k, v in count.items()))
node.destroy_node()
rclpy.shutdown()
