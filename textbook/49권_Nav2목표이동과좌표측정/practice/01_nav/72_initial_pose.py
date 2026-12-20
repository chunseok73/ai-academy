# 49권 · 10 실습 72 2D Pose Estimate: 로봇이 어디 있는지 Nav2에 알려 주기 (수업 11/27 (3) 3) origin 좌표 초기화)
from ros_lib import show

show(["timeout -s INT 3 ros2 run tf2_ros tf2_echo map base_footprint 2>&1 | head -1",
      'ros2 topic pub -t 3 /initialpose geometry_msgs/msg/PoseWithCovarianceStamped "{header: {frame_id: map}, pose: {pose: {position: {x: 0.0, y: 0.0}, orientation: {z: 0.0, w: 1.0}}}}"',
      "timeout -s INT 3 ros2 run tf2_ros tf2_echo map base_footprint 2>&1 | grep -v Waiting | head -5"],
     bg=["ros2 launch navigation.launch.py"], wait=6.0)
