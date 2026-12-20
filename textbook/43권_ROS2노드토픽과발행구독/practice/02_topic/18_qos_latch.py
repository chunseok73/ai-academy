# 43권 · 10 실습 18 늦게 온 구독자도 받는 토픽 (QoS durability), 수업 soo_pose_now.py
# 터미널 2가 위치를 "한 번" 보낸 뒤 3초 지나서 구독을 시작한다
from ros_lib import show

show([
    'ros2 topic info /amcl_pose -v | grep -E "Node name|Endpoint type|Durability"',
    "python3 pose_now.py volatile",
    "python3 pose_now.py",
], bg=["python3 pose_once.py"], wait=3.0, bg_log=True)
