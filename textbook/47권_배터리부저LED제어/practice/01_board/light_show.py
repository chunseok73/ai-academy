# 47권 · 10 실습 59 파이썬으로 RGB 두 개를 번갈아 깜빡이기 (수업 11/24에 수강생이 올린 '사이키 조명' 예제를 짧게)
# 수업 예제는 Ctrl+C까지 계속이지만, 여기서는 2초 뒤에 끄고 끝냄. 끝날 때 반드시 끄는 것(finally)이 중요
import time

import rclpy
from study_board_msgs.msg import LedState, RGBState, RGBStates

rclpy.init()
node = rclpy.create_node("light_show")
pub = node.create_publisher(RGBStates, "/study_board/set_rgb", 10)
led = node.create_publisher(LedState, "/study_board/set_led", 10)
deadline = time.monotonic() + 3.0
while time.monotonic() < deadline and (pub.get_subscription_count() == 0 or led.get_subscription_count() == 0):
    rclpy.spin_once(node, timeout_sec=0.05)


def send_rgb(c1, c2):
    pub.publish(RGBStates(states=[RGBState(index=1, red=c1[0], green=c1[1], blue=c1[2]),
                                  RGBState(index=2, red=c2[0], green=c2[1], blue=c2[2])]))
    rclpy.spin_once(node, timeout_sec=0.005)


OFF = (0, 0, 0)
palette = [(255, 0, 0), (0, 0, 255), (0, 255, 0), (255, 0, 255), (0, 255, 255), (255, 220, 0)]
step_delay = 0.25                                     # 수업 예제는 0.08초 (그림에서 보이게 늘림)
led.publish(LedState(id=1, on_time=0.2, off_time=0.2, repeat=5))   # 보드 LED도 깜빡 (수업 (4))
sent = 0
try:
    t_end = time.monotonic() + 2.0
    idx = 0
    while time.monotonic() < t_end:
        color = palette[idx % len(palette)]
        send_rgb(color, OFF) if idx % 2 == 0 else send_rgb(OFF, color)   # 1, 2번 번갈아
        sent += 1
        time.sleep(step_delay)
        idx += 1
finally:
    send_rgb(OFF, OFF)                                # 도중에 Ctrl+C로 멈춰도 끄고 끝냄
print(f"색 명령 {sent}번 + 끄기 1번 보냄")
time.sleep(0.3)
node.destroy_node()
rclpy.shutdown()
