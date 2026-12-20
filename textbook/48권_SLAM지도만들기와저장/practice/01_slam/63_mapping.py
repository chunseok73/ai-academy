# 48권 · 10 실습 63 SLAM으로 지도 만들고 저장하기 (수업 11/30 순서: SLAM 켜기 -> 천천히 주행 -> map_saver_cli)
from ros_lib import show

show(["python3 drive_path.py",
      "ros2 topic list | grep -E '^/map|^/scan|^/odom|^/tf'",
      "ros2 topic echo /map --once --field info",
      "mkdir -p saved_maps && cd saved_maps && ros2 run nav2_map_server map_saver_cli -f map_study --ros-args -p map_subscribe_transient_local:=true",
      "ls -l",
      "cat map_study.yaml"],
     bg=["python3 fake_robot.py --ros-args -p odom_scale:=1.03 -p odom_yaw_bias:=0.01 -p out:=run", "ros2 run slam_toolbox async_slam_toolbox_node --ros-args --params-file slam_params.yaml", "python3 record_run.py run"], wait=4.0, bg_log=True)
