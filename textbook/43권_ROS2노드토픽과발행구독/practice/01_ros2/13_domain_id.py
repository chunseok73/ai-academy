# 43권 · 10 실습 13 ROS_DOMAIN_ID: 같은 번호끼리만 서로 보임
# 터미널 2의 talker는 ros_env.sh의 43번. 터미널 1에서 번호를 바꿔 조회해 본다
from ros_lib import show

show([
    "echo $ROS_DOMAIN_ID",
    "ros2 topic list",
    "ROS_DOMAIN_ID=44 ros2 topic list",
    'ROS_DOMAIN_ID=44 ros2 topic echo /chatter --once; echo "끝 코드 $?"',
    "ros2 topic echo /chatter --once",
], bg=["ros2 run demo_nodes_py talker"], wait=3.0)
