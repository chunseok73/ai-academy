# 49권 · 10 실습 73 좌표 재기: origin에서 재고, 키보드로 물체 앞까지 가서 다시 재기 (수업 11/27 (3), 11/30 [2단계] [3단계])
# red cube: 경기장 오른쪽 아래의 작은 물체 (왼쪽 면 x = 0.50 m)   green cube: 왼쪽 위의 물체 (아래 면 y = 0.60 m)
from ros_lib import HERE, show

(HERE / "_out" / "positions.json").unlink(missing_ok=True)
show(['ros2 topic pub -t 3 /initialpose geometry_msgs/msg/PoseWithCovarianceStamped "{header: {frame_id: map}, pose: {pose: {position: {x: 0.0, y: 0.0}, orientation: {z: 0.0, w: 1.0}}}}" > /dev/null',
      "python3 measure_pose.py origin",
      "python3 teleop_keys.py d:3.14 w:7.0 a:3.14 w:2.4",
      "python3 measure_pose.py 'red cube'",
      "python3 teleop_keys.py s:2.4 a:3.14 w:10.0 a:3.14 w:7.0 d:3.14 w:0.5",
      "python3 measure_pose.py 'green cube'",
      "cat _out/positions.json"],
     bg=["ros2 launch navigation.launch.py"], wait=6.0)
