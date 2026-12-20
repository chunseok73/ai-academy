# 43권 · 10 실습 19 토픽 이름 바꿔 실행하기 (--ros-args -r), 수업 12/02 teleop의 cmd_vel:=/controller/cmd_vel
from ros_lib import show

show([
    "ros2 node list",
    "ros2 topic list",
    "ros2 topic echo /controller/chatter --once",
    'ros2 topic echo /chatter --once; echo "끝 코드 $?"',
], bg=["ros2 run demo_nodes_py talker --ros-args -r chatter:=/controller/chatter -r __node:=my_talker"], wait=3.0)
