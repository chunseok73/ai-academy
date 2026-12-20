# 43권 · 10 실습 14 명령으로 발행하기: 수업의 /cmd_vel 명령을 turtlesim 거북이에게
# 터미널 2: turtlesim (Ubuntu 창에서는 거북이 창이 뜸. 교재는 화면 없이 실행)
from ros_lib import show

GO = '"{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}"'
STOP = '"{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}"'
show([
    "ros2 node list",
    "ros2 topic list -t",
    "ros2 topic info /turtle1/cmd_vel",
    "ros2 topic echo /turtle1/pose --once",
    f"ros2 topic pub -r 10 -t 10 /turtle1/cmd_vel geometry_msgs/msg/Twist {GO} | tail -2",
    "ros2 topic echo /turtle1/pose --once",
    f"ros2 topic pub -r 10 -t 10 /turtle1/cmd_vel geometry_msgs/msg/Twist {GO} > /dev/null && "
    f"ros2 topic pub -r 10 -t 3 /turtle1/cmd_vel geometry_msgs/msg/Twist {STOP} > /dev/null",
    "ros2 topic echo /turtle1/pose --once",
], bg=["ros2 run turtlesim turtlesim_node"])
