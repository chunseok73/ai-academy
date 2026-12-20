# 43권 · 10 실습 9 ROS 2 준비 확인 (Ubuntu-22.04 창에서는 source ros_env.sh 후 아래 명령을 하나씩)
from ros_lib import show

show([
    "printenv ROS_DISTRO",
    'echo "ROS_DOMAIN_ID=$ROS_DOMAIN_ID ROS_LOCALHOST_ONLY=$ROS_LOCALHOST_ONLY"',
    "which ros2",
    "ros2 pkg list | wc -l",
    'ros2 pkg list | grep -E "^(rclpy|turtlesim|demo_nodes_py|teleop_twist_keyboard|nav2_msgs)$"',
    'python3 -c "import rclpy; print(rclpy.__name__, \'불러오기 OK\')"',
])
