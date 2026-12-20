# 44권 · 10 실습 25 지금 위치와 방향 읽기 (수업 11/27 좌표 수집: tf2_echo map base_footprint)
from ros_lib import show

show([
    "python3 move_once.py 0.5 0 0.5 2",
    "timeout -s INT 2.5 ros2 run tf2_ros tf2_echo map base_footprint 2>&1 | head -9",
    "python3 yaw_tools.py",
], bg=["ros2 run turtlesim turtlesim_node", "python3 tf_from_pose.py"])
