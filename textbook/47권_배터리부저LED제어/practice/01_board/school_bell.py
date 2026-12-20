# 47권 · 10 실습 57 부저로 '학교종' 연주 (수업 11/24에 수강생이 올린 예제를 연습용 보드 토픽으로)
# 사용: python3 school_bell.py          (음표마다 울림+쉼 시간만큼 기다리며 보냄, 수업 예제와 같음)
#       python3 school_bell.py rush     (기다리지 않고 한꺼번에 보냄)
import sys
import time

import rclpy
from study_board_msgs.msg import BuzzerState

rush = len(sys.argv) > 1 and sys.argv[1] == "rush"
rclpy.init()
node = rclpy.create_node("school_bell_player")
pub = node.create_publisher(BuzzerState, "/study_board/set_buzzer", 10)
deadline = time.monotonic() + 3.0                     # 1. 받는 쪽(보드)이 연결될 때까지 최대 3초
while time.monotonic() < deadline:
    rclpy.spin_once(node, timeout_sec=0.05)
    if pub.get_subscription_count() > 0:
        break
time.sleep(0.2)
pub.publish(BuzzerState(freq=0, on_time=0.02, off_time=0.02, repeat=1))   # 2. 소리 없는 준비 음표 (수업: 첫 음표가 씹히는 것 막기)
time.sleep(0.06)

C, D, E, F, G, A, B = 523, 587, 659, 698, 784, 880, 988   # 도 레 미 파 솔 라 시 (Hz)
notes = [
    (G, 0.20, 0.04), (G, 0.20, 0.04), (A, 0.20, 0.04), (A, 0.20, 0.04),   # 솔 솔 라 라
    (G, 0.20, 0.04), (G, 0.20, 0.04), (E, 0.44, 0.04),                     # 솔 솔 미
    (G, 0.20, 0.04), (G, 0.20, 0.04), (E, 0.20, 0.04), (E, 0.20, 0.04),   # 솔 솔 미 미
    (D, 0.68, 0.04),                                                       # 레
    (G, 0.20, 0.04), (G, 0.20, 0.04), (A, 0.20, 0.04), (A, 0.20, 0.04),   # 솔 솔 라 라
    (G, 0.20, 0.04), (G, 0.20, 0.04), (E, 0.44, 0.04),                     # 솔 솔 미
    (G, 0.20, 0.04), (E, 0.20, 0.04), (D, 0.20, 0.04), (E, 0.20, 0.04),   # 솔 미 레 미
    (C, 0.68, 0.04),                                                       # 도
]
t0 = time.monotonic()
for freq, on_t, off_t in notes:
    pub.publish(BuzzerState(freq=freq, on_time=on_t, off_time=off_t, repeat=1))
    rclpy.spin_once(node, timeout_sec=0.01)
    if not rush:
        time.sleep(on_t + off_t)                      # 이 음표가 끝날 때까지 기다림
print(f"음표 {len(notes)}개를 {time.monotonic() - t0:.2f}초 동안 보냄 ({'한꺼번에' if rush else '기다리며'})")
time.sleep(0.5)
node.destroy_node()
rclpy.shutdown()
