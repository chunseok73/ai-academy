# 49권 · 10 실습 74 잰 좌표로 보내 보기 (수업 11/27 5) 좌표 검증, 12/03 status 보기)
# 10 실습 73을 먼저 실행 (_out/positions.json). 로봇은 green cube 앞에 서 있는 상태로 다시 켬
import json

from nav_math import goal_cmd, yaw_to_zw
from ros_lib import HERE, show

pos = json.loads((HERE / "_out" / "positions.json").read_text(encoding="utf-8"))
g = pos["green cube"]
z, w = yaw_to_zw(g[4])
init = ('ros2 topic pub -t 3 /initialpose geometry_msgs/msg/PoseWithCovarianceStamped '
        f'"{{header: {{frame_id: map}}, pose: {{pose: {{position: {{x: {g[0]}, y: {g[1]}}}, orientation: {{z: {z}, w: {w}}}}}}}}}" > /dev/null')
show([init,
      goal_cmd(pos["red cube"]) + " --feedback | grep -E 'accepted|distance_remaining|finished'",
      "timeout -s INT 3 ros2 run tf2_ros tf2_echo map base_footprint 2>&1 | grep -E 'Translation|degree' | head -2",
      goal_cmd(pos["origin"]),
      "timeout -s INT 3 ros2 run tf2_ros tf2_echo map base_footprint 2>&1 | grep -E 'Translation|degree' | head -2"],
     bg=[f"ros2 launch navigation.launch.py x:={g[0]} y:={g[1]} yaw:={g[4]}", "python3 status_watch.py"], wait=6.0, bg_log=True)
