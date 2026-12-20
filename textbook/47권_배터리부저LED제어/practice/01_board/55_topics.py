# 47권 · 10 실습 55 보드 토픽과 메시지 확인, 배터리 전압 읽기 (수업 11/24 (0), (1))
from ros_lib import show

show([
    'ros2 topic list -t | grep -iE "battery|buzzer|led|rgb"',
    "ros2 interface show std_msgs/msg/UInt16",
    "ros2 interface show study_board_msgs/msg/BuzzerState",
    "ros2 interface show study_board_msgs/msg/RGBStates",
    "ros2 interface show study_board_msgs/msg/LedState",
    "ros2 topic echo /study_board/battery --once",
    "timeout -s INT 3.5 ros2 topic hz /study_board/battery",
], bg=["python3 fake_board.py"])
