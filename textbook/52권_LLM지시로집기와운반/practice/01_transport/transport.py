# 52권 · 10 실습 100~103 연습용 운반 노드: 수업 navigation_transport.py(12/02)와 vllm_navigation_transport.py(12/03)를 합친 모양
#   받음 /agent_process/result (std_msgs/String, LLM 답 JSON): move('이름') -> Nav2로 가기, pick('이름') -> 집기, place('이름') -> 놓기
#        /nav_goal (geometry_msgs/PoseStamped): 그 자리로 가서 1번째는 집기, 2번째는 놓기 ... (수업 12/02 navigation_transport)
#   알림 /tts_node/tts_text (std_msgs/String): LLM의 대답 (TTS 노드가 말함)
#   부름 /navigate_to_pose 액션(연습용 Nav2), /automatic_pick/pick·place·set_box 서비스와 action_finish 토픽(연습용 automatic_pick)
# 수업에서 pick의 상자는 VLLM이 카메라 그림에서 찾아 줌 -> 여기서는 51권 color_detect가 같은 일을 함 (빨간 큐브 -> red)
# 파라미터 old_tts(false): true면 수업 12/03에 고치기 전처럼 대답을 글자 그대로 publish (TypeError로 처리 스레드가 멈춤)
import math
import queue
import signal
import threading

import rclpy
from action_msgs.msg import GoalStatus
from geometry_msgs.msg import PoseStamped
from nav2_msgs.action import NavigateToPose
from rclpy.action import ActionClient
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from rclpy.signals import SignalHandlerOptions
from std_msgs.msg import Bool, String
from std_srvs.srv import Trigger
from study_transport_msgs.srv import SetBox

import pick_sim
from color_lib import color_detect
from plan_lib import read_json, split_call, why_bad
from positions import POSITIONS

STATUS = {GoalStatus.STATUS_SUCCEEDED: "SUCCEEDED", GoalStatus.STATUS_ABORTED: "ABORTED", GoalStatus.STATUS_CANCELED: "CANCELED"}


def wait(future, timeout=None):
    """다른 스레드(실행기)가 future를 끝낼 때까지 기다림"""
    done = threading.Event()
    future.add_done_callback(lambda f: done.set())
    if future.done():
        done.set()
    return done.wait(timeout)


class Transport(Node):
    def __init__(self):
        super().__init__("transport")
        cb = ReentrantCallbackGroup()
        self.old_tts = self.declare_parameter("old_tts", False).value
        self.create_subscription(String, "/agent_process/result", self.on_result, 10, callback_group=cb)
        self.create_subscription(PoseStamped, "/nav_goal", self.on_nav_goal, 10, callback_group=cb)
        self.create_subscription(Bool, "/automatic_pick/action_finish", lambda m: m.data and self.finished.set(), 10,
                                 callback_group=cb)
        self.tts_pub = self.create_publisher(String, "/tts_node/tts_text", 10)
        self.scene_pub = self.create_publisher(String, "/study_scene", 10)
        self.nav = ActionClient(self, NavigateToPose, "/navigate_to_pose", callback_group=cb)
        self.arm = {m: self.create_client(Trigger, f"/automatic_pick/{m}", callback_group=cb) for m in ("pick", "place")}
        self.box = self.create_client(SetBox, "/automatic_pick/set_box", callback_group=cb)
        self.finished = threading.Event()
        self.jobs = queue.Queue()
        self.goals = 0
        self.at = None                                           # 마지막으로 간 곳 (None: 모름 = 아무데서나, 앞에 있다고 봄)
        threading.Thread(target=self.worker, daemon=True).start()
        self.get_logger().info("운반 노드 준비: /agent_process/result, /nav_goal을 기다림")

    # ------------------------------------------------ 받기 (바로 끝내고, 일은 worker 스레드가 차례로)
    def on_result(self, msg):
        data = read_json(msg.data)
        if not isinstance(data, dict):
            self.get_logger().warn(f"JSON이 아님: {msg.data!r}")
            return
        calls = [str(c) for c in data.get("action", [])]
        bad = [f"{c} ({why_bad(c)})" for c in calls if why_bad(c)]
        if bad:                                                   # 하나라도 이상하면 아무것도 하지 않음 (50권)
            self.get_logger().warn(f"막음: {', '.join(bad)} -> 전체를 실행하지 않음")
            self.tts_pub.publish(String(data="그 일은 할 수 없어요"))
            return
        self.get_logger().info(f"받은 할 일: {calls}")
        self.jobs.put(("say", str(data.get("response", ""))))
        for c in calls:
            self.jobs.put(split_call(c))

    def on_nav_goal(self, msg):
        p, q = msg.pose.position, msg.pose.orientation
        yaw = math.degrees(math.atan2(2 * q.w * q.z, 1 - 2 * q.z * q.z))
        self.goals += 1
        mode = "pick" if self.goals % 2 else "place"             # 수업 12/02: 첫 목표는 집으러, 두 번째는 놓으러
        kind = "cube" if mode == "pick" else "box"
        near = min((k for k in POSITIONS if k.endswith(kind)), key=lambda k: math.dist(POSITIONS[k][:2], (p.x, p.y)))
        self.get_logger().info(f"/nav_goal {self.goals}번째 ({p.x:.3f}, {p.y:.3f}) -> 가서 {mode} (가장 가까운 {near})")
        self.jobs.put(("goto", [p.x, p.y, 0.0, 0.0, yaw, near]))
        self.jobs.put((mode, near))

    # ------------------------------------------------ 차례로 하기
    def worker(self):
        while True:
            name, arg = self.jobs.get()
            if name == "say":
                if self.old_tts:
                    self.tts_pub.publish(arg)                     # 고치기 전: 글자를 그대로 -> TypeError, 이 스레드가 죽음
                else:
                    self.tts_pub.publish(String(data=arg))        # 고친 뒤: String 메시지로 감싸서 (수업 12/03)
                continue
            ok = {"move": lambda: self.go(POSITIONS[arg], arg), "goto": lambda: self.go(arg, "nav_goal", arg[5]),
                  "pick": lambda: self.hand("pick", arg), "place": lambda: self.hand("place", arg)}[name]()
            if not ok:
                left = self.jobs.qsize()
                with self.jobs.mutex:
                    self.jobs.queue.clear()
                self.get_logger().warn(f"{name}('{arg}') 실패 -> 남은 일 {left}개를 하지 않음")
                self.tts_pub.publish(String(data="운반하지 못했어요"))

    def go(self, rec, label, near=None):
        goal = NavigateToPose.Goal()
        goal.pose.header.frame_id = "map"
        goal.pose.pose.position.x, goal.pose.pose.position.y = float(rec[0]), float(rec[1])
        h = math.radians(rec[4]) / 2
        goal.pose.pose.orientation.z, goal.pose.pose.orientation.w = math.sin(h), math.cos(h)
        self.get_logger().info(f"move {label}: ({rec[0]:.3f}, {rec[1]:.3f}), {rec[4]:.1f}도로 출발")
        if not self.nav.wait_for_server(timeout_sec=5.0):
            self.get_logger().error("/navigate_to_pose 가 없음 (Nav2를 켰나요?)")
            return False
        fut = self.nav.send_goal_async(goal)
        wait(fut)
        if not fut.result().accepted:
            return False
        res = fut.result().get_result_async()
        wait(res)
        status = res.result().status
        self.get_logger().info(f"move {label}: {STATUS.get(status, status)}")
        self.at = (near or label) if status == GoalStatus.STATUS_SUCCEEDED else "어딘가"
        return status == GoalStatus.STATUS_SUCCEEDED

    def hand(self, mode, name):
        here = [name] if self.at in (None, name) else []          # 연습용: 그 물건 앞에 있을 때만 카메라에 보임
        self.scene_pub.publish(String(data=",".join(here)))
        img, _ = pick_sim.scene_image(here)
        found = color_detect(img, [{"color_name": name.split()[0], "detect_type": "rect"}])
        if not found:
            self.get_logger().warn(f"{mode}: 지금 있는 곳({self.at})의 카메라 화면에서 {name}을(를) 찾지 못함")
            return False
        f = found[0]
        x1, y1 = f["x"] - f["width"] // 2, f["y"] - f["height"] // 2
        box = SetBox.Request(x_min=x1, y_min=y1, x_max=x1 + f["width"], y_max=y1 + f["height"])
        self.finished.clear()
        wait(self.arm[mode].call_async(Trigger.Request()))
        wait(self.box.call_async(box))
        self.get_logger().info(f"{mode} {name}: 상자 [{box.x_min}, {box.y_min}, {box.x_max}, {box.y_max}] -> action_finish 기다림")
        if not self.finished.wait(20.0):
            self.get_logger().warn(f"{mode} {name}: 20초 안에 action_finish가 오지 않음")
            return False
        self.get_logger().info(f"{mode} {name}: 끝")
        return True


def main():
    rclpy.init(signal_handler_options=SignalHandlerOptions.NO)        # Ctrl+C를 파이썬이 받게 (48권 '끝낼 때')
    signal.signal(signal.SIGINT, signal.default_int_handler)
    node = Transport()
    ex = MultiThreadedExecutor(num_threads=4)
    ex.add_node(node)
    try:
        while rclpy.ok():
            ex.spin_once(timeout_sec=0.1)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.try_shutdown()


if __name__ == "__main__":
    main()
