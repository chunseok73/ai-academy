# 45권 · 10 실습 40 영상 한 장 받아 numpy 배열로 바꾸고 저장 (수업 rqt_image_view의 'Save as Image'를 코드로)
from pathlib import Path

import cv2
import numpy as np
import rclpy
from cv_bridge import CvBridge
from sensor_msgs.msg import Image

rclpy.init()
node = rclpy.create_node("grab_image")
got = {}
node.create_subscription(Image, "/study_cam/rgb0/image", lambda m: got.setdefault("rgb", m), 10)
node.create_subscription(Image, "/study_cam/depth0/image_raw", lambda m: got.setdefault("depth", m), 10)
while len(got) < 2:
    rclpy.spin_once(node, timeout_sec=0.1)

bridge = CvBridge()
rgb = bridge.imgmsg_to_cv2(got["rgb"], desired_encoding="rgb8")      # Image -> numpy (세로, 가로, 3)
depth = bridge.imgmsg_to_cv2(got["depth"], desired_encoding="passthrough")   # 16UC1 그대로 (세로, 가로)
for key, arr in (("rgb", rgb), ("depth", depth)):
    m = got[key]
    print(f"{key:5s}: {m.width}×{m.height}, encoding {m.encoding}, step {m.step}바이트 × 높이 {m.height} "
          f"= data {len(m.data)}바이트 -> numpy {arr.shape} {arr.dtype}")
print(f"1초에 15장이면 컬러 영상만 {len(got['rgb'].data) * 15 / 1e6:.1f} MB/초")

for x, y, what in [(320, 240, "가운데"), (115, 330, "파란 큐브"), (320, 400, "가까운 테두리 띠"), (320, 60, "벽"), (30, 30, "왼쪽 위 구석")]:
    print(f"x={x:3d}, y={y:3d} {what:10s}: 색(R, G, B) {tuple(int(v) for v in rgb[y, x])}, 거리 {depth[y, x]} mm")

out = Path(__file__).resolve().parent / "_out"
out.mkdir(exist_ok=True)
cv2.imwrite(str(out / "rgb.png"), cv2.cvtColor(rgb, cv2.COLOR_RGB2BGR))   # OpenCV는 BGR 순서로 저장
np.save(out / "depth.npy", depth)
print("저장: _out/rgb.png, _out/depth.npy")
node.destroy_node()
rclpy.shutdown()
