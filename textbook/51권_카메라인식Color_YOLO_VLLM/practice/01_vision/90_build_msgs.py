# 51권 · 10 실습 90 메시지 패키지 만들기: 수업 로봇의 interfaces/srv/SetColorDetectParam과 같은 모양의 연습용 패키지
from ros_lib import show

show(["mkdir -p $STUDY_WS/src && cp -r study_vision_msgs $STUDY_WS/src/",
      "cd $STUDY_WS && colcon build --packages-select study_vision_msgs 2>&1 | grep -v '^$'; cd - > /dev/null",
      "source $STUDY_WS/install/setup.bash",
      "ros2 interface list | grep study_vision",
      "ros2 interface show study_vision_msgs/srv/SetColorDetectParam"])
