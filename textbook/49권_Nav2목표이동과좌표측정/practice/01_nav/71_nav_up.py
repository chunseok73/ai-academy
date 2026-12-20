# 49권 · 10 실습 71 Nav2 켜고 준비 확인 (수업 11/27 (1), 12/03 준비 확인)
from ros_lib import show

show(["ros2 node list",
      "ros2 param get /map_server yaml_filename",
      "ros2 action list",
      "ros2 action info /navigate_to_pose",
      "ros2 interface show nav2_msgs/action/NavigateToPose --no-comments | grep -v '^\\s'"],
     bg=["ros2 launch navigation.launch.py"], wait=6.0, bg_log=True)
