# 43권 · 10 실습 10 노드 두 개가 토픽으로 이야기하기 (ROS 2 예제 talker와 listener)
# 터미널 2: 말하는 노드(발행), 터미널 3: 듣는 노드(구독), 터미널 1: 조회 명령
from ros_lib import show

show([
    "ros2 node list",
    "ros2 topic list",
    "ros2 topic list -t",
    "ros2 node info /listener",
], bg=["ros2 run demo_nodes_py talker", "ros2 run demo_nodes_py listener"], wait=3.5, bg_log=True)
