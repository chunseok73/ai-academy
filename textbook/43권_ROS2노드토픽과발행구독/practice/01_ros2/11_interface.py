# 43권 · 10 실습 11 메시지 형식 보기 (ros2 interface)
from ros_lib import show

show([
    "ros2 interface show std_msgs/msg/String",
    "ros2 interface show geometry_msgs/msg/Twist",
    "ros2 interface proto geometry_msgs/msg/Twist",
    "ros2 interface show std_msgs/msg/UInt16",
    "ros2 interface show sensor_msgs/msg/LaserScan --no-comments | cut -d'#' -f1",
    "python3 twist_msg.py",
])
