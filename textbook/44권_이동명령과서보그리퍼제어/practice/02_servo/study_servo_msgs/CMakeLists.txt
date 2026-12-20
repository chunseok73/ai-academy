cmake_minimum_required(VERSION 3.8)
project(study_servo_msgs)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)

# msg 파일로 C++와 파이썬용 메시지 코드를 만들어 줌
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/ServoPosition.msg"
  "msg/ServosPosition.msg"
)

ament_export_dependencies(rosidl_default_runtime)
ament_package()
