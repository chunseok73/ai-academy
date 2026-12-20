# 50권 · 10 실습 85 연습용 운반 노드: 수업 vllm_navigation_transport.py처럼 /agent_process/result(LLM 답)를 받아 동작을 차례로 실행
# 받음 /agent_process/result (std_msgs/String, 글자 안에 JSON)   알림 /tts_node/tts_text (std_msgs/String, 대답 -> TTS 노드가 말함)
# 진짜는 move -> /navigate_to_pose 액션(49권), pick·place -> 카메라와 팔. 연습용은 무엇을 할지만 출력
import ast
import json
import signal

import rclpy
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from std_msgs.msg import String

POSITIONS = {"origin": [0.0, 0.0, 90.0], "red cube": [0.22, -0.70, 0.0], "green cube": [-0.72, 0.35, 90.0],   # 49권처럼 잰 좌표
             "blue cube": [0.09, 0.62, 2.7], "red box": [-0.33, 0.98, 91.3], "green box": [-0.13, 0.98, 89.2],
             "blue box": [0.14, 0.96, 88.8]}
ALLOWED = {"move", "pick", "place"}


def read_json(text):
    s = text[text.find("{"): text.rfind("}") + 1]
    for read in (json.loads, ast.literal_eval):
        try:
            return read(s)
        except (ValueError, SyntaxError):
            pass
    return None


def split_call(call):
    """"pick('red cube')" -> ("pick", "red cube"). 모양이 다르면 None"""
    try:
        node = ast.parse(call, mode="eval").body
    except SyntaxError:
        return None
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and len(node.args) == 1
            and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)):
        return node.func.id, node.args[0].value
    return None


class Transport(Node):
    def __init__(self):
        super().__init__("fake_transport")
        self.create_subscription(String, "/agent_process/result", self.on_result, 10)
        self.tts_pub = self.create_publisher(String, "/tts_node/tts_text", 10)
        self.get_logger().info("운반 노드 준비: /agent_process/result를 기다림")

    def on_result(self, msg):
        data = read_json(msg.data)
        if not isinstance(data, dict):
            self.get_logger().warn(f"JSON이 아님: {msg.data!r}")
            return
        calls = [str(c) for c in data.get("action", [])]
        bad = [c for c in calls if (p := split_call(c)) is None or p[0] not in ALLOWED or p[1] not in POSITIONS]
        if bad:                                                           # 하나라도 이상하면 아무것도 하지 않고 그렇게 말함
            self.get_logger().warn(f"막음: {', '.join(bad)} -> 전체를 실행하지 않음")
            self.tts_pub.publish(String(data="그 일은 할 수 없어요"))
            return
        self.tts_pub.publish(String(data=str(data.get("response", ""))))    # String 메시지로 감싸서 (수업 12/03 TypeError 고친 곳)
        for call in calls:
            name, where = split_call(call)
            if name == "move":
                x, y, yaw = POSITIONS[where]
                self.get_logger().info(f"{call}: /navigate_to_pose로 ({x}, {y}), {yaw}도")
            else:
                self.get_logger().info(f"{call}: 팔로 {'집기' if name == 'pick' else '놓기'} (연습용이라 기록만)")


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)        # Ctrl+C를 파이썬이 받게 (48권 '끝낼 때')
    signal.signal(signal.SIGINT, signal.default_int_handler)
    node = Transport()
    try:
        while rclpy.ok():
            rclpy.spin_once(node, timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
