# 47권 · 10 실습 54 연습용 보드 메시지 빌드 (44권 10 실습 27과 같은 순서)
from ros_lib import show

show([
    "find study_board_msgs -name '*.msg' | sort",
    "rm -rf $STUDY_WS && mkdir -p $STUDY_WS/src && cp -r study_board_msgs $STUDY_WS/src/",
    "cd $STUDY_WS && colcon build 2>&1 | tail -3",
    "source $STUDY_WS/install/setup.bash",
    "ros2 interface list | grep study_board_msgs",
])
