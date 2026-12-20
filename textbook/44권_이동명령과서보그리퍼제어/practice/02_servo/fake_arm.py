# 44권 · 10 실습 28 연습용 로봇 팔: 서보 명령을 받아 정한 시간 동안 천천히 움직이는 흉내
# 받음 /study_arm/set_position (ServosPosition), 알림 /study_arm/state (ServosPosition, 지금 위치, 1초에 20번)
# 서비스 /study_arm/stop (비상 정지), /study_arm/init_pose (모두 500으로, 수업 init_pose.launch.py의 생각)
# 고장 방지(수업 11/26 landerpi-pad): 범위 밖 위치는 줄이고, 너무 빠른 동작은 시간을 늘리고, 없는 번호는 무시
import time

import rclpy
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from std_srvs.srv import Trigger
from study_servo_msgs.msg import ServoPosition, ServosPosition

# 서보 번호: 1 베이스 회전, 2~4 팔 관절, 5 손목 회전, 10 그리퍼 (수업 11/24)
LIMITS = {1: (100, 900), 2: (150, 850), 3: (150, 850), 4: (150, 850), 5: (100, 900), 10: (150, 700)}
MAX_SPEED = 1000       # 1초에 최대 1000 (0~1000 전체를 1초보다 빨리 돌지 않음)


class FakeArm(Node):
    def __init__(self):
        super().__init__("fake_arm")
        self.now = {i: 500.0 for i in LIMITS}           # 지금 위치 (켜면 모두 가운데)
        self.moves = {}                                 # 번호: (출발, 목표, 시작 시각, 걸릴 시간)
        self.create_subscription(ServosPosition, "/study_arm/set_position", self.on_command, 10)
        self.state_pub = self.create_publisher(ServosPosition, "/study_arm/state", 10)
        self.create_service(Trigger, "/study_arm/stop", self.on_stop)
        self.create_service(Trigger, "/study_arm/init_pose", self.on_init)
        self.create_timer(0.05, self.tick)
        self.get_logger().info("연습용 팔 준비: 서보 " + ", ".join(map(str, LIMITS)))

    def start(self, targets, duration):
        t0 = time.monotonic()
        for sid, goal in targets.items():
            if sid in self.moves:
                left = self.moves[sid][2] + self.moves[sid][3] - t0
                self.get_logger().warn(f"id{sid} 움직이는 중에 새 명령 (남은 {left:.2f}초)")
            self.moves[sid] = (self.now[sid], goal, t0, duration)
            self.get_logger().info(f"명령 받음 id{sid} {self.now[sid]:.0f}→{goal} ({duration:.2f}초)")

    def on_command(self, msg):
        targets = {}
        for p in msg.position:
            if p.id not in LIMITS:
                self.get_logger().warn(f"없는 서보 번호 {p.id} → 무시")
                continue
            lo, hi = LIMITS[p.id]
            goal = min(max(p.position, lo), hi)
            if goal != p.position:
                self.get_logger().warn(f"범위 밖 id{p.id} {p.position} → {goal} (범위 {lo}~{hi})")
            targets[p.id] = goal
        if not targets:
            return
        need = max(abs(g - self.now[i]) for i, g in targets.items()) / MAX_SPEED
        duration = msg.duration
        if duration < need:
            self.get_logger().warn(f"너무 빠름 {duration:.2f}초 → {need:.2f}초로 늘림")
            duration = need
        self.start(targets, max(duration, 0.0))

    def on_stop(self, request, response):
        self.moves.clear()
        self.get_logger().warn("비상 정지: " + ", ".join(f"id{i}={v:.0f}" for i, v in self.now.items()))
        response.success, response.message = True, "stopped"
        return response

    def on_init(self, request, response):
        self.start({i: 500 for i in LIMITS}, 2.0)
        response.success, response.message = True, "init_pose"
        return response

    def tick(self):
        t = time.monotonic()
        for sid, (a, b, t0, d) in list(self.moves.items()):
            k = 1.0 if d <= 0 else min(1.0, (t - t0) / d)
            self.now[sid] = a + (b - a) * k
            if k >= 1.0:
                del self.moves[sid]
        msg = ServosPosition()
        msg.position = [ServoPosition(id=i, position=round(v)) for i, v in self.now.items()]
        self.state_pub.publish(msg)


def main():
    rclpy.init()
    node = FakeArm()
    try:
        rclpy.spin(node)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass


if __name__ == "__main__":
    main()
