# 51권 · 10 실습 90 연습용 color_detect 노드: 수업 12/07 로봇의 color_detect와 같은 이름·모양
#   서비스 /color_detect/set_param (study_vision_msgs/srv/SetColorDetectParam): 찾을 색과 모양을 정함
#   알림   /color_detect/color_info (study_vision_msgs/msg/ColorsInfo): 찾은 것, 1초에 15번
#          /color_detect/image_result (sensor_msgs/msg/Image): 찾은 것을 그린 영상
# 카메라 대신 color_lib.make_scene으로 그린 그림을 씀. 빨간 큐브가 8초마다 좌우로 왔다 갔다 함
import math
import signal
import time

import rclpy
from cv_bridge import CvBridge
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from sensor_msgs.msg import Image
from study_vision_msgs.msg import ColorInfo, ColorsInfo
from study_vision_msgs.srv import SetColorDetectParam

from color_lib import LAB_RANGES, color_detect, draw, make_scene

RATE = 15


class ColorDetectNode(Node):
    def __init__(self):
        super().__init__("color_detect")
        self.targets = []                                      # 처음에는 아무것도 찾지 않음
        self.bridge = CvBridge()
        self.info_pub = self.create_publisher(ColorsInfo, "~/color_info", 10)     # ~ 는 노드 이름: /color_detect/...
        self.image_pub = self.create_publisher(Image, "~/image_result", 10)
        self.create_service(SetColorDetectParam, "~/set_param", self.set_param)
        self.t0 = time.monotonic()
        self.n = 0
        self.create_timer(1 / RATE, self.tick)
        self.get_logger().info("color_detect 준비: set_param으로 찾을 색을 정하세요")

    def set_param(self, req, res):
        bad = [d.color_name for d in req.data if d.color_name not in LAB_RANGES or d.detect_type not in ("rect", "circle")]
        if bad:
            res.success, res.message = False, f"모르는 색이나 모양: {bad}"
            return res
        self.targets = [{"color_name": d.color_name, "detect_type": d.detect_type} for d in req.data]
        self.get_logger().info(f"찾을 것: {self.targets}")
        res.success, res.message = True, "set_param"
        return res

    def tick(self):
        red_x = int(320 + 150 * math.sin(2 * math.pi * (time.monotonic() - self.t0) / 8))
        rgb = make_scene(red_x=red_x, seed=self.n % 30)       # 잡음은 30가지를 돌려 씀
        self.n += 1
        found = color_detect(rgb, self.targets)
        msg = ColorsInfo()
        msg.data = [ColorInfo(color=f["color"], x=f["x"], y=f["y"], width=f["width"], height=f["height"],
                              radius=f["radius"], angle=float(f["angle"])) for f in found]
        self.info_pub.publish(msg)
        self.image_pub.publish(self.bridge.cv2_to_imgmsg(draw(rgb, found), encoding="rgb8"))


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)     # Ctrl+C를 파이썬이 받게 (48권 '끝낼 때')
    signal.signal(signal.SIGINT, signal.default_int_handler)
    node = ColorDetectNode()
    try:
        while rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
