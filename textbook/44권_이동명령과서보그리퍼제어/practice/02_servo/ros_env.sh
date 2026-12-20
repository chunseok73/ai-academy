# 44권 · ROS 2 실습 환경(10-5). Ubuntu-22.04 창에서 이 폴더로 와서:  source ros_env.sh
source /opt/ros/humble/setup.bash
export ROS_DOMAIN_ID=44
export ROS_LOCALHOST_ONLY=1
# 메시지 패키지를 빌드하는 작업 공간. 경로에 한글이 있으면 빌드가 실패하므로 리눅스 홈(영어 경로)에 둠 (수업은 ~/ros2_ws)
export STUDY_WS=${STUDY_WS:-$HOME/study_ws}
if [ -f $STUDY_WS/install/setup.bash ]; then source $STUDY_WS/install/setup.bash; fi   # 빌드한 메시지를 쓸 수 있게
echo "ROS 2 $ROS_DISTRO 준비 (ROS_DOMAIN_ID=$ROS_DOMAIN_ID, 작업 공간 $STUDY_WS)"
