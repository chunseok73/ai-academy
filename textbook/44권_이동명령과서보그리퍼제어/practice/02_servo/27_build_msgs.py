# 44권 · 10 실습 27 메시지 패키지 만들고 빌드하기 (colcon build)
from ros_lib import show

show([
    "find study_servo_msgs -type f | sort",
    "rm -rf $STUDY_WS && mkdir -p $STUDY_WS/src",
    "cp -r study_servo_msgs $STUDY_WS/src/",
    "cd $STUDY_WS && colcon build",
    "ls $STUDY_WS",
    "source $STUDY_WS/install/setup.bash",
    "ros2 interface show study_servo_msgs/msg/ServosPosition",
    'python3 -c "from study_servo_msgs.msg import ServosPosition, ServoPosition; print(ServosPosition(duration=1.0, position=[ServoPosition(id=1, position=600)]))"',
])
