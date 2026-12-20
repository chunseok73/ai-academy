# 44권 · 10 실습 31 고장 방지: 범위 밖, 너무 빠름, 없는 번호, 비상 정지, 처음 자세
from ros_lib import show

POS = "ros2 topic pub --once /study_arm/set_position study_servo_msgs/msg/ServosPosition"
show([
    f'{POS} "{{duration: 0.5, position: [{{id: 10, position: 900}}]}}" > /dev/null',
    f'{POS} "{{duration: 0.1, position: [{{id: 1, position: 900}}]}}" > /dev/null',
    f'{POS} "{{duration: 1.0, position: [{{id: 7, position: 500}}]}}" > /dev/null',
    "sleep 1",
    f'{POS} "{{duration: 3.0, position: [{{id: 1, position: 100}}]}}" > /dev/null',
    "sleep 1",
    "ros2 service call /study_arm/stop std_srvs/srv/Trigger",
    "sleep 0.5; ros2 topic echo /study_arm/state --once --field position | head -2",
    "ros2 service call /study_arm/init_pose std_srvs/srv/Trigger > /dev/null",
    "sleep 2.5; ros2 topic echo /study_arm/state --once --field position | head -2",
], bg=["python3 fake_arm.py"], bg_log=True)
