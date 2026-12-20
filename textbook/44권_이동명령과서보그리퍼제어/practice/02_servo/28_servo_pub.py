# 44권 · 10 실습 28 서보 명령 보내기 (수업 11/24 서보 명령을 연습용 팔에)
from ros_lib import show

POS = "ros2 topic pub --once /study_arm/set_position study_servo_msgs/msg/ServosPosition"
show([
    "ros2 topic list | grep study_arm",
    "ros2 topic info /study_arm/set_position",
    "ros2 interface show $(ros2 topic type /study_arm/set_position)",
    f'{POS} "{{duration: 4.0, position: [{{id: 1, position: 600}}]}}"',
    "ros2 topic echo /study_arm/state --once --field position | head -1 | cut -c1-58",
    "sleep 1; ros2 topic echo /study_arm/state --once --field position | head -1 | cut -c1-58",
    "sleep 3; ros2 topic echo /study_arm/state --once --field position | head -1 | cut -c1-58",
    f'{POS} "{{duration: 0.5, position: [{{id: 10, position: 600}}]}}"',
    f'{POS} "{{duration: 2.0, position: [{{id: 1, position: 600}}, {{id: 2, position: 550}}, {{id: 3, position: 450}}, {{id: 10, position: 300}}]}}"',
    "sleep 2.5; ros2 topic echo /study_arm/state --once",
], bg=["python3 fake_arm.py"], bg_log=True)
