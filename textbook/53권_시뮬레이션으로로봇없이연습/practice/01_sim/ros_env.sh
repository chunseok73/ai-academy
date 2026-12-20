# 53권 · ROS 2와 Gazebo 실습 환경. Ubuntu-22.04 창에서 이 폴더로 와서:  source ros_env.sh
source /opt/ros/humble/setup.bash
export ROS_DOMAIN_ID=53
export ROS_LOCALHOST_ONLY=1
# Gazebo(Ignition Fortress)끼리 주고받는 통신도 이 컴퓨터 안에서만, 이 권의 이름(study53)으로만
export IGN_IP=127.0.0.1
export IGN_PARTITION=study53
echo "ROS 2 $ROS_DISTRO 준비 (ROS_DOMAIN_ID=$ROS_DOMAIN_ID, Gazebo 이름 $IGN_PARTITION)"
