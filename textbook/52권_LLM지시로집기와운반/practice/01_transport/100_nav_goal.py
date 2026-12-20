# 52권 · 10 실습 100 좌표로 보내 집고 놓기 (수업 12/02: soo_pose_now.py로 좌표 읽기, /nav_goal로 이동 후 집기·놓기, origin 복귀)
from nav_math import goal_cmd, yaw_to_zw
from ros_lib import show
from positions import POSITIONS


def nav_goal(rec):
    """수업 12/02 모양: ros2 topic pub --once /nav_goal geometry_msgs/msg/PoseStamped "..." """
    z, w = yaw_to_zw(rec[4])
    return ("ros2 topic pub --once /nav_goal geometry_msgs/msg/PoseStamped "
            f'"{{header: {{frame_id: map}}, pose: {{position: {{x: {rec[0]}, y: {rec[1]}}}, orientation: {{z: {z}, w: {w}}}}}}}" > /dev/null')


init = ('ros2 topic pub -t 3 /initialpose geometry_msgs/msg/PoseWithCovarianceStamped '
        '"{header: {frame_id: map}, pose: {pose: {orientation: {w: 1.0}}}}" > /dev/null')        # 2D Pose Estimate: origin
show([init,
      "ros2 param get /map_server yaml_filename",
      "printf 'origin\n' | python3 -u pose_now.py",
      nav_goal(POSITIONS["red cube"]),
      "timeout 60 ros2 topic echo /automatic_pick/action_finish --once",
      nav_goal(POSITIONS["red box"]),
      "timeout 60 ros2 topic echo /automatic_pick/action_finish --once",
      "printf 'after place\n' | python3 -u pose_now.py | grep -v '^이름'",
      goal_cmd(POSITIONS["origin"]) + " | grep -E 'accepted|finished|status'"],
     bg=["ros2 launch transport.launch.py", "python3 status_watch.py"], wait=6.0, bg_log=True)
