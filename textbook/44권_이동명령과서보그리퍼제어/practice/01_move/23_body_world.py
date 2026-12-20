# 44권 · 10 실습 23 cmd_vel은 "로봇이 보는 방향" 기준: 90도 돈 뒤의 linear.x는 지도의 어느 쪽?
from ros_lib import show

show([
    "python3 move_once.py 0.5 0 0 2",         # 처음(동쪽을 봄) 앞으로
    "python3 move_once.py 0 0 1.5708 1",      # 왼쪽으로 90도 (π/2 rad/s로 1초)
    "python3 move_once.py 0.5 0 0 2",         # 같은 '앞으로' 명령
    "python3 move_once.py 0 0.5 0 2",         # 같은 '왼쪽으로' 명령
], bg=["ros2 run turtlesim turtlesim_node"])
