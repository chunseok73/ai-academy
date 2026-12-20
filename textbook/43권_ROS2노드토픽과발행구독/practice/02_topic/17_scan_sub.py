# 43권 · 10 실습 17 라이다 토픽 조회와 구독 노드 (수업 11/24 라이다 테스트 순서 그대로, 라이다만 연습용)
from ros_lib import show

show([
    'ros2 topic list | grep -iE "scan|lidar"',
    "timeout -s INT 4 ros2 topic hz /scan | tail -2",
    "ros2 topic info /scan",
    "ros2 topic echo /scan --once --field angle_min",
    "ros2 topic echo /scan --once --field angle_max",
    "ros2 topic echo /scan --once --field angle_increment",
    "ros2 topic echo /scan --once --field range_min",
    "ros2 topic echo /scan --once --field range_max",
    "ros2 topic echo /scan --once --field ranges | cut -c1-90",
    "python3 nearest.py 5",
], bg=["python3 fake_scan.py"])
