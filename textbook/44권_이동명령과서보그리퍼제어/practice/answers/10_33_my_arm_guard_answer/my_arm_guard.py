# 44권 · 10 실습 33 해답: 팔 명령 검사 노드 (요청 -> 검사 -> 팔)
import rclpy
from rclpy.executors import ExternalShutdownException
from study_servo_msgs.msg import ServoPosition, ServosPosition

RANGES = {1: (200, 800), 10: (200, 600)}     # 쓸 수 있는 번호와 범위
MIN_DURATION = 0.5                           # 이보다 빠른 동작은 막음(시간을 늘림)

rclpy.init()
node = rclpy.create_node("my_arm_guard")
pub = node.create_publisher(ServosPosition, "/study_arm/set_position", 10)


def on_request(msg):
    fixes, out = [], []
    for p in msg.position:
        if p.id not in RANGES:
            fixes.append(f"id{p.id} 뺌")
            continue
        lo, hi = RANGES[p.id]
        pos = min(max(p.position, lo), hi)
        if pos != p.position:
            fixes.append(f"id{p.id} {p.position}→{pos}")
        out.append(ServoPosition(id=p.id, position=pos))
    duration = msg.duration
    if duration < MIN_DURATION:
        fixes.append(f"{duration:.2f}초→{MIN_DURATION}초")
        duration = MIN_DURATION
    text = ", ".join(f"id{p.id}={p.position}" for p in out) + f" ({duration:.2f}초)"
    if not out:
        print("막음:", ", ".join(fixes))
        return
    pub.publish(ServosPosition(duration=float(duration), position=out))
    print(("고침: " + ", ".join(fixes) + " → " if fixes else "통과: ") + text)


node.create_subscription(ServosPosition, "/study_arm/request", on_request, 10)
try:
    rclpy.spin(node)
except (KeyboardInterrupt, ExternalShutdownException):
    pass
