# 48권 · 10 실습 62 SLAM 전에 확인할 것: 라이다(/scan), 바퀴 위치(/odom), 좌표 관계(TF)
from ros_lib import show

show(["ros2 topic list",
      "ros2 topic echo /scan --once --field header",
      "timeout -s INT 4 ros2 run tf2_ros tf2_echo base_footprint laser_frame 2>&1 | grep -v Waiting | head -4",
      "timeout -s INT 4 ros2 run tf2_ros tf2_echo odom base_footprint 2>&1 | grep -v Waiting | head -4",
      "timeout -s INT 4 ros2 run tf2_ros tf2_echo map base_footprint 2>&1 | head -2"],
     bg=["python3 fake_robot.py"])
