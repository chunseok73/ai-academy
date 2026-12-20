# 45권 · 10 실습 42 IMU 토픽 확인 (수업 11/24 IMU 테스트: 손으로 로봇을 기울이며 값 보기)
# 자세마다 연습용 IMU를 새로 켬: 평평 -> 20도 숙임 -> 제자리 회전
from ros_lib import show

show([
    "ros2 topic list | grep -i imu",
    "timeout -s INT 3 ros2 topic hz /study_imu",
    "ros2 topic echo /study_imu --once",
], bg=["python3 fake_imu.py --ros-args -p pose:=flat"])
show(["ros2 topic echo /study_imu --once --field linear_acceleration",
      "ros2 topic echo /study_imu --once --field angular_velocity"], bg=["python3 fake_imu.py --ros-args -p pose:=tilt20"])
show(["ros2 topic echo /study_imu --once --field angular_velocity"], bg=["python3 fake_imu.py --ros-args -p pose:=turn"])
