# 43권 · 10 실습 12 통신 방법 세 가지: 토픽(10 실습 10), 서비스, 액션
# 터미널 2: 서비스 서버(두 수 더하기), 터미널 3: 액션 서버(피보나치 수열, 한 단계에 1초)
from ros_lib import show

show([
    "ros2 service list | grep add",
    "ros2 service type /add_two_ints",
    "ros2 interface show example_interfaces/srv/AddTwoInts",
    'ros2 service call /add_two_ints example_interfaces/srv/AddTwoInts "{a: 2, b: 3}"',
    "ros2 interface show std_srvs/srv/Trigger",
    "ros2 action list",
    "ros2 interface show action_tutorials_interfaces/action/Fibonacci",
    'ros2 action send_goal /fibonacci action_tutorials_interfaces/action/Fibonacci "{order: 4}" --feedback',
], bg=["ros2 run demo_nodes_py add_two_ints_server",
       "ros2 run action_tutorials_py fibonacci_action_server"], wait=3.0)
