# 45권 · 10 실습 34 라이다 토픽 확인 (수업 11/24 라이다 테스트 (1), (2)를 연습용 라이다로)
from ros_lib import show

show([
    'ros2 topic list | grep -iE "scan|lidar"',
    "timeout -s INT 3.5 ros2 topic hz /scan",
    "ros2 topic info /scan",
    "ros2 topic echo /scan --once --field header",
    "ros2 topic echo /scan --once --field angle_min",
    "ros2 topic echo /scan --once --field angle_max",
    "ros2 topic echo /scan --once --field angle_increment",
    "ros2 topic echo /scan --once --field range_min",
    "ros2 topic echo /scan --once --field range_max",
    "ros2 topic echo /scan --once --field ranges | head -c 300; echo",
], bg=["python3 fake_lidar.py"], bg_log=True)
