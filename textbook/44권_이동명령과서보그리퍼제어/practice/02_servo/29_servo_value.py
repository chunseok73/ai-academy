# 44권 · 10 실습 29 서보 값과 각도, 음수를 보내면? (수업 11/26 질문: position에 음수를 넣을 수 없음)
# --once는 받는 노드가 연결될 때까지 기다리므로 터미널 2에 연습용 팔을 켜 둠
from ros_lib import show

show([
    "python3 servo_math.py",
    'ros2 topic pub --once /study_arm/set_position study_servo_msgs/msg/ServosPosition "{duration: 1.0, position: [{id: 1, position: -100}]}"; echo "끝 코드 $?"',
], bg=["python3 fake_arm.py"])
