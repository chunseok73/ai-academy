# 43권 · 10 실습 15 토픽 조회 명령: type, interface show, echo --field, hz, info -v
from ros_lib import show

show([
    "ros2 topic type /turtle1/pose",
    "ros2 interface show $(ros2 topic type /turtle1/pose)",
    "ros2 topic echo /turtle1/pose --once --field x",
    "ros2 topic echo /turtle1/pose --once --field theta",
    "timeout -s INT 4 ros2 topic hz /turtle1/pose | tail -2",
    'ros2 topic info /turtle1/pose -v | grep -E "Node name|Endpoint type|Reliability|Durability"',
    'ros2 topic echo /turtle1/pose --once --field x  // 시작 위치; echo "끝 코드 $?"',
    "ros2 topic echo /turtle1/pose --once --field x  # 시작 위치",
], bg=["ros2 run turtlesim turtlesim_node"])
