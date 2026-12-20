# 52권 · 10 실습 99 집기 부품만 따로 (수업 12/01 pick&place (2) 부품 확인, (3) 수동 pick, (4) 수동 place)
# 수업은 VNC 'image' 창에서 마우스로 큐브를 드래그했음 -> 여기서는 set_box 서비스로 같은 상자를 줌
from ros_lib import show

S = "study_transport_msgs/srv/SetBox"
CUBE = '"{x_min: 305, y_min: 61, x_max: 355, y_max: 111}"'        # 화면 속 빨간 큐브를 둘러싼 상자
BOX = '"{x_min: 400, y_min: 15, x_max: 600, y_max: 55}"'          # 화면 위쪽의 빨간 상자
show(["ros2 service list | grep automatic_pick",
      "ros2 service type /automatic_pick/set_box",
      f"ros2 interface show {S}",
      "ros2 topic list | grep automatic_pick",
      "ros2 service call /automatic_pick/pick std_srvs/srv/Trigger | tail -2",
      f"ros2 service call /automatic_pick/set_box {S} {CUBE} | tail -2",
      "timeout 15 ros2 topic echo /automatic_pick/action_finish --once",
      "ros2 topic pub --once /study_scene std_msgs/msg/String \"{data: 'red box'}\" > /dev/null",
      "ros2 service call /automatic_pick/place std_srvs/srv/Trigger | tail -2",
      f"ros2 service call /automatic_pick/set_box {S} {BOX} | tail -2",
      "timeout 15 ros2 topic echo /automatic_pick/action_finish --once"],
     bg=["python3 fake_pick.py"], wait=3.0, bg_log=True)

print("\n===== 수업 12/03에 고치기 전의 값 (P 0.0015, d_y 10, pick_stop [291, 97]) =====")
show(["ros2 service call /automatic_pick/pick std_srvs/srv/Trigger > /dev/null",
      f"ros2 service call /automatic_pick/set_box {S} {CUBE} | tail -2",
      "timeout 10 ros2 topic echo /automatic_pick/action_finish --once; echo \"(끝난 신호 없음: $?)\""],
     bg=["python3 fake_pick.py --ros-args -p P:=0.0015 -p d_y:=10 -p 'pick_stop:=[291, 97]'"], wait=3.0, bg_log=True)

print("\n===== 집는 곳에서 빨간 상자도 보일 때 (수업 12/02 주의) =====")
show(["ros2 topic pub --once /study_scene std_msgs/msg/String \"{data: 'red cube,red box'}\" > /dev/null",
      "ros2 service call /automatic_pick/pick std_srvs/srv/Trigger > /dev/null",
      f"ros2 service call /automatic_pick/set_box {S} {CUBE} | tail -2",
      "timeout 10 ros2 topic echo /automatic_pick/action_finish --once; echo \"(끝난 신호 없음: $?)\""],
     bg=["python3 fake_pick.py"], wait=3.0, bg_log=True)
