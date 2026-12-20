# 45권 · 10 실습 39 연습용 카메라: 수업 로봇 카메라 토픽과 같은 모양으로 컬러 영상과 깊이 영상을 보냄
# 알림 /study_cam/rgb0/image (Image rgb8 640×480), /study_cam/depth0/image_raw (Image 16UC1, mm), 1초에 15번
# 그림: 벽, 바닥, 주황빛 노란 테두리 띠, 파란 큐브(멈춤), 빨간 큐브(8초마다 좌우로 왔다 갔다)
import math
import time

import numpy as np
import rclpy
from cv_bridge import CvBridge
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from sensor_msgs.msg import Image

W, H, RATE = 640, 480, 15
WALL, TAPE, RED, BLUE = (225, 225, 220), (235, 150, 30), (200, 30, 30), (30, 60, 190)


def background():
    rgb = np.zeros((H, W, 3), np.uint8)
    rgb[:140] = WALL
    rgb[140:] = np.linspace(120, 170, H - 140).astype(np.uint8)[:, None, None]   # 바닥: 가까울수록 밝게
    rgb[168:176] = TAPE                                     # 먼 테두리 띠 (수업 12/03: 지도의 노란 테두리)
    rgb[392:408] = TAPE                                     # 가까운 테두리 띠
    rgb[300:360, 80:150] = BLUE
    depth = np.zeros((H, W), np.uint16)
    depth[:140] = 2400                                      # 벽까지 2.4 m (깊이 영상은 mm 정수)
    depth[140:] = np.linspace(2200, 300, H - 140).astype(np.uint16)[:, None]
    depth[300:360, 80:150] = 900
    depth[:60, :120] = 0                                    # 반사가 약해 못 잰 곳은 0
    return rgb, depth


class FakeCamera(Node):
    def __init__(self):
        super().__init__("fake_camera")
        self.bridge = CvBridge()
        self.bg_rgb, self.bg_depth = background()
        self.rgb_pub = self.create_publisher(Image, "/study_cam/rgb0/image", 10)
        self.depth_pub = self.create_publisher(Image, "/study_cam/depth0/image_raw", 10)
        self.t0 = time.monotonic()
        self.create_timer(1 / RATE, self.tick)
        self.get_logger().info(f"연습용 카메라 준비: {W}×{H}, 1초에 {RATE}장")

    def tick(self):
        rgb, depth = self.bg_rgb.copy(), self.bg_depth.copy()
        cx = int(320 + 180 * math.sin(2 * math.pi * (time.monotonic() - self.t0) / 8))   # 빨간 큐브 가운데 x
        rgb[205:275, cx - 35:cx + 35] = RED
        depth[205:275, cx - 35:cx + 35] = 600
        stamp = self.get_clock().now().to_msg()
        for pub, img, enc in ((self.rgb_pub, rgb, "rgb8"), (self.depth_pub, depth, "16UC1")):
            msg = self.bridge.cv2_to_imgmsg(img, encoding=enc)   # numpy 배열 -> Image 메시지
            msg.header.stamp, msg.header.frame_id = stamp, "camera_link"
            pub.publish(msg)


def main():
    rclpy.init()
    node = FakeCamera()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
