# 47권 · 10 실습 58 RGB LED 색 바꾸기와 신호등 (수업 11/24 (3)을 연습용 보드로)
from ros_lib import show

RGB = "ros2 topic pub --once /study_board/set_rgb study_board_msgs/msg/RGBStates"
BUZ = "ros2 topic pub --once /study_board/set_buzzer study_board_msgs/msg/BuzzerState"


def both(r, g, b, r2=None, g2=None, b2=None):
    r2, g2, b2 = (r, g, b) if r2 is None else (r2, g2, b2)
    return f'"{{states: [{{index: 1, red: {r}, green: {g}, blue: {b}}}, {{index: 2, red: {r2}, green: {g2}, blue: {b2}}}]}}"'


LIGHTS = ('for c in "255 0 0" "255 255 0" "0 255 0"; do read -r r g b <<< "$c"; '
          f'{RGB} "{{states: [{{index: 1, red: $r, green: $g, blue: $b}}, {{index: 2, red: $r, green: $g, blue: $b}}]}}" > /dev/null; '
          f'{BUZ} "{{freq: 1900, on_time: 0.1, off_time: 0.01, repeat: 1}}" > /dev/null; sleep 1; done')
show([
    f"{RGB} {both(255, 0, 0)}",                               # 1) 빨강
    f"{RGB} {both(0, 255, 0)} > /dev/null",                   # 2) 초록
    f"{RGB} {both(0, 0, 255)} > /dev/null",                   # 3) 파랑
    f"{RGB} {both(255, 225, 0, 255, 255, 0)} > /dev/null",    # 4) 노랑 (수업 명령 그대로: 1번 green 225)
    f"{RGB} {both(0, 0, 0)} > /dev/null",                     # 5) 끄기
    LIGHTS,                                                   # 신호등: 빨강 > 노랑 > 초록, 부저와 함께
    f'{RGB} "{{states: [{{index: 3, red: 255, green: 0, blue: 0}}]}}" > /dev/null',    # 없는 번호
], bg=["python3 fake_board.py --ros-args -p out:=rgb"], bg_log=True)
