# 51권 · 10 실습 91 연습용 color_detect 노드에 수업 12/07 명령 그대로 (서비스 타입 이름만 study_vision_msgs)
from ros_lib import show

show(["ros2 node list",
      "ros2 topic list | grep color_detect",
      "ros2 service list | grep color_detect",
      "ros2 service type /color_detect/set_param",
      "ros2 topic echo /color_detect/color_info --once",
      "ros2 service call /color_detect/set_param study_vision_msgs/srv/SetColorDetectParam \"{data: [{color_name: 'red', detect_type: 'rect'}]}\"",
      "ros2 topic echo /color_detect/color_info --once",
      "ros2 service call /color_detect/set_param study_vision_msgs/srv/SetColorDetectParam \"{data: [{color_name: 'red', detect_type: 'rect'}, {color_name: 'blue', detect_type: 'circle'}]}\" | tail -2",
      "ros2 topic echo /color_detect/color_info --once",
      "ros2 service call /color_detect/set_param study_vision_msgs/srv/SetColorDetectParam \"{data: [{color_name: 'purple', detect_type: 'rect'}]}\" | tail -2",
      "timeout -s INT 6 ros2 topic hz /color_detect/color_info"],
     bg=["python3 color_detect_node.py"], wait=3.0, bg_log=True)
