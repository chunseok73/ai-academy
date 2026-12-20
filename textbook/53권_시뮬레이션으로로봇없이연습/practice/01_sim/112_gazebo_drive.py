# 10 실습 112 · 물리 시뮬레이터 Gazebo에서 수업 11/24 명령 그대로 움직이기
# 터미널 2에 Gazebo(화면 없이)와 다리를 켜고, 수업 명령을 보낸 뒤 /odom으로 도착 자리를 읽음. 경우마다 Gazebo를 새로 켬
from ros_lib import show

STOP = ('ros2 topic pub -r 10 -t 3 /cmd_vel geometry_msgs/msg/Twist '
        '"{linear: {x: 0.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}" > /dev/null')
CASES = [("straight", "(3) 직진 후 정지", (0.1, 0.0, 0.0), 10),
         ("arc", "(9) 전진하며 좌회전", (0.1, 0.0, 0.5), 10),
         ("side", "옆걸음", (0.0, 0.1, 0.0), 10),
         ("wall", "0.2 m/s로 4초 = 0.8 m, 그런데 x=0.6에 벽", (0.2, 0.0, 0.0), 40)]

for name, note, (x, y, z), times in CASES:
    print(f"===== {note} =====")
    show([f"python3 odom_now.py 12 _out/{name}.csv > /dev/null &    # 12초 동안 위치 기록 (10 실습 113에서 그림으로)",
          f'ros2 topic pub -r 10 -t {times} /cmd_vel geometry_msgs/msg/Twist '
          f'"{{linear: {{x: {x}, y: {y}, z: 0.0}}, angular: {{x: 0.0, y: 0.0, z: {z}}}}}" > /dev/null && \\\n  ' + STOP,
          "wait $!                                # 기록이 끝날 때까지 기다림",
          "python3 odom_now.py"],
         bg=["ros2 launch gazebo.launch.py"], wait=6)
