# 45권 · ROS 2 실습 환경. Ubuntu-22.04 창에서 이 폴더로 와서:  source ros_env.sh
source /opt/ros/humble/setup.bash     # ROS 2 Humble 명령(ros2)과 파이썬 모듈(rclpy, cv_bridge)
export ROS_DOMAIN_ID=45               # 같은 번호끼리만 서로 보임 (43권 10 실습 13)
export ROS_LOCALHOST_ONLY=1           # 이 PC 안에서만 통신
echo "ROS 2 $ROS_DISTRO 준비 (ROS_DOMAIN_ID=$ROS_DOMAIN_ID)"
