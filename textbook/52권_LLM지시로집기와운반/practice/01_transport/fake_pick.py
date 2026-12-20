# 52권 · 10 실습 99 연습용 automatic_pick 노드: 수업 12/01 automatic_pick과 같은 이름·순서
#   서비스 /automatic_pick/pick, /automatic_pick/place (std_srvs/srv/Trigger): 집기·놓기 시작 -> 상자 기다림
#          /automatic_pick/set_box (study_transport_msgs/srv/SetBox): 물체 상자 (수업은 마우스 드래그나 VLLM이 줌)
#          /automatic_pick/init_finish (std_srvs/srv/Empty): 준비 확인용
#   알림   /automatic_pick/action_finish (std_msgs/msg/Bool): 성공했을 때만 data: true (실패 신호는 없음, 수업과 같음)
#   동작   set_box -> 상자 가운데 색 채취 -> 그 색의 가장 큰 덩어리를 따라 바퀴로 다가감(pick_sim) -> 팔 동작 -> action_finish
# 연습용이라 카메라 앞에 무엇이 있는지는 /study_scene 토픽(글자, "red cube,red box")으로 정함. 바퀴는 /cmd_vel로 움직이지 않고 모형만 계산
# 파라미터: P(0.0008), d_y(15), pick_stop([320, 240]), place_stop([345, 220]) - 수업 12/03에 고친 값이 기본
import signal
import threading
import time

import cv2
import numpy as np
import rclpy
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from std_msgs.msg import Bool, String
from std_srvs.srv import Empty, Trigger
from study_transport_msgs.srv import SetBox

import pick_sim
from color_lib import LAB_RANGES, color_detect


def color_name(rgb_pixel):
    """한 픽셀의 색 이름 (LAB 범위 안에 드는 것). 없으면 None"""
    lab = cv2.cvtColor(np.uint8([[rgb_pixel]]), cv2.COLOR_RGB2LAB)[0, 0]
    for name, (lo, hi) in LAB_RANGES.items():
        if all(lo[i] <= lab[i] <= hi[i] for i in range(3)):
            return name
    return None


class FakePick(Node):
    def __init__(self):
        super().__init__("automatic_pick")
        self.P = self.declare_parameter("P", 0.0008).value
        self.d_y = self.declare_parameter("d_y", 15).value
        self.stop = {"pick": list(self.declare_parameter("pick_stop", [320, 240]).value),
                     "place": list(self.declare_parameter("place_stop", [345, 220]).value)}
        self.items = ["red cube"]
        self.mode = None
        self.finish_pub = self.create_publisher(Bool, "~/action_finish", 10)
        self.create_service(Trigger, "~/pick", lambda req, res: self.start("pick", res))
        self.create_service(Trigger, "~/place", lambda req, res: self.start("place", res))
        self.create_service(SetBox, "~/set_box", self.set_box)
        self.create_service(Empty, "~/init_finish", lambda req, res: res)
        self.create_subscription(String, "/study_scene", self.on_scene, 10)
        self.get_logger().info(f"팔 초기 자세 navigation_pick_init_ai. P={self.P}, d_y={self.d_y}, "
                               f"pick_stop={self.stop['pick']}, place_stop={self.stop['place']}")

    def on_scene(self, msg):
        self.items = [s.strip() for s in msg.data.split(",") if s.strip()]

    def start(self, mode, res):
        self.mode = mode
        self.get_logger().info(f"{mode} 시작: 화면에서 물체 상자(set_box)를 기다림")
        res.success, res.message = True, f"start {mode}"
        return res

    def set_box(self, req, res):
        if self.mode is None:
            res.success, res.message = False, "pick이나 place를 먼저 부르세요"
            return res
        img, objects = pick_sim.scene_image(self.items)
        cx, cy = (req.x_min + req.x_max) // 2, (req.y_min + req.y_max) // 2
        color = color_name(img[cy, cx])                                  # 상자 '가운데 점'의 색을 채취
        if color is None:
            res.success, res.message = False, f"상자 가운데 ({cx}, {cy})에 아는 색이 없음"
            return res
        blob = color_detect(img, [{"color_name": color, "detect_type": "rect"}])[0]     # 그 색의 가장 큰 덩어리를 따라감
        target = next(name for name, (x1, y1, x2, y2) in objects if x1 <= blob["x"] <= x2 and y1 <= blob["y"] <= y2)
        self.get_logger().info(f"색 채취: ({cx}, {cy}) -> {color}. 따라갈 덩어리: 가운데 ({blob['x']}, {blob['y']}) = {target}")
        mode, self.mode = self.mode, None
        threading.Thread(target=self.run, args=(mode, blob["y"], target), daemon=True).start()   # 서비스는 바로 대답
        res.success, res.message = True, "set_box"
        return res

    def run(self, mode, start_y, target):
        stop_y = self.stop[mode][1]
        r = pick_sim.approach(self.P, self.d_y, stop_y, d0=pick_sim.distance_of(start_y))
        for t, y, d, v in r["log"][::8]:                                 # 진짜처럼 시간을 두고 기록 (0.5초마다)
            self.get_logger().info(f"  {t:4.1f}초  보이는 y {y:6.1f} (기준 {stop_y})  거리 {d:.3f} m  속도 {v:+.3f} m/s")
            time.sleep(8 / pick_sim.RATE)
        want = "cube" if mode == "pick" else "box"
        lo, hi = pick_sim.GRAB if mode == "pick" else pick_sim.DROP
        if r["time"] is None:
            why = "시간 안에 기준점에 멈추지 못함"
        elif not target.endswith(want):
            why = f"{want}가 아닌 {target}를 따라감"
        elif not lo <= r["final"] <= hi:
            why = f"멈춘 거리 {r['final']:.3f} m가 팔이 닿는 {lo}~{hi} m 밖"
        else:
            why = None
        if why:
            self.get_logger().warn(f"{mode} 실패: {why} (action_finish를 보내지 않음)")
        else:
            self.get_logger().info(f"멈춘 거리 {r['final']:.3f} m -> 팔 동작 navigation_{mode}")
            time.sleep(1.0)
            self.finish_pub.publish(Bool(data=True))
            self.get_logger().info(f"{mode} 성공 -> action_finish true")


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)        # Ctrl+C를 파이썬이 받게 (48권 '끝낼 때')
    signal.signal(signal.SIGINT, signal.default_int_handler)
    node = FakePick()
    try:
        while rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
