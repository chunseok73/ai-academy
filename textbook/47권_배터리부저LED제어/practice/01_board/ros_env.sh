# 47권 · ROS 2 실습 환경. Ubuntu-22.04 창에서 이 폴더로 와서:  source ros_env.sh
source /opt/ros/humble/setup.bash
export ROS_DOMAIN_ID=47
export ROS_LOCALHOST_ONLY=1
# 메시지 패키지를 빌드하는 작업 공간. 경로에 한글이 있으면 빌드가 실패하므로 리눅스 홈(영어 경로)에 둠 (44권 10 실습 27)
export STUDY_WS=${STUDY_WS:-$HOME/study_ws}
if [ -f $STUDY_WS/install/setup.bash ]; then source $STUDY_WS/install/setup.bash; fi
echo "ROS 2 $ROS_DISTRO 준비 (ROS_DOMAIN_ID=$ROS_DOMAIN_ID, 작업 공간 $STUDY_WS)"
