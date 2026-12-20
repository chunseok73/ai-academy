# 47권 · 10 실습 61 해답: 배터리 상태 표시등
from collections import deque

import rclpy
from rclpy.executors import ExternalShutdownException
from std_msgs.msg import UInt16
from study_board_msgs.msg import BuzzerState, RGBState, RGBStates

GREEN, YELLOW, RED = (0, 255, 0), (255, 255, 0), (255, 0, 0)
NAMES = {GREEN: "초록", YELLOW: "노랑", RED: "빨강"}

rclpy.init()
node = rclpy.create_node("my_battery_light")
rgb_pub = node.create_publisher(RGBStates, "/study_board/set_rgb", 10)
buz_pub = node.create_publisher(BuzzerState, "/study_board/set_buzzer", 10)
recent = deque(maxlen=5)
state = {"color": None}


def on_battery(msg):
    recent.append(msg.data)
    avg = sum(recent) / len(recent)
    color = GREEN if avg >= 7600 else YELLOW if avg >= 7000 else RED
    if color == state["color"]:
        return
    state["color"] = color
    r, g, b = color
    rgb_pub.publish(RGBStates(states=[RGBState(index=i, red=r, green=g, blue=b) for i in (1, 2)]))
    if color == RED:
        buz_pub.publish(BuzzerState(freq=1900, on_time=0.1, off_time=0.1, repeat=3))
    print(f"색: {NAMES[color]} ({avg / 1000:.2f} V)")


node.create_subscription(UInt16, "/study_board/battery", on_battery, 10)
try:
    rclpy.spin(node)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
