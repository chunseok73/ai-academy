# 48권 · 10 실습 65 /map(OccupancyGrid)을 한 번 받아 칸 값을 셈: 0 빈 곳, 100 벽, -1 모름
import numpy as np
import rclpy
from nav_msgs.msg import OccupancyGrid
from rclpy.qos import DurabilityPolicy, QoSProfile

rclpy.init()
node = rclpy.create_node("map_count")
got = []
qos = QoSProfile(depth=1, durability=DurabilityPolicy.TRANSIENT_LOCAL)   # map_server는 한 번 보내고 남겨 둠 (43권 TRANSIENT_LOCAL)
node.create_subscription(OccupancyGrid, "/map", got.append, qos)
while not got:
    rclpy.spin_once(node, timeout_sec=0.5)
m = got[0]
d = np.array(m.data)
names = {0: "빈 곳", 100: "벽", -1: "모름"}
print(f"/map 받음: {m.info.width}×{m.info.height}칸, " + ", ".join(f"{names[v]}({v}) {(d == v).sum()}칸" for v in (0, 100, -1)))
