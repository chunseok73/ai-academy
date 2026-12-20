# 44권 · 10 실습 22 속도 × 시간 = 거리, 각속도 × 시간 = 각도 (수업 11/24 이동 명령 (1)~(13)을 거북이로)
# 명령마다 거북이를 처음 자리로 되돌림(/reset 서비스)
from ros_lib import show

RESET = "ros2 service call /reset std_srvs/srv/Empty > /dev/null"
moves = [
    "0.5 0 0 2",        # (1) 직진: 0.5칸/초로 2초
    "-0.5 0 0 2",       # (4) 후진
    "0 0.5 0 2",        # (5) 왼쪽으로 이동 (linear.y)
    "0 -0.5 0 2",       # (6) 오른쪽으로 이동
    "0 0 0.5 3.1",      # (13) 90도 좌회전: 0.5 rad/s로 31번
    "0 0 -0.5 3.1",     # (8) 제자리 우회전
    "0.5 0 0.5 3.1",    # (9) 전진하며 좌회전
    "0.5 0.5 0 2",      # (11) 대각선 이동
]
cmds = []
for m in moves:
    cmds += [RESET, f"python3 move_once.py {m}"]
show(cmds, bg=["ros2 run turtlesim turtlesim_node"])
