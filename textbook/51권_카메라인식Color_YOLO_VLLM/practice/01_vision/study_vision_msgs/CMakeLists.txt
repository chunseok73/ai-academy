cmake_minimum_required(VERSION 3.8)
project(study_vision_msgs)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/ColorDetect.msg"
  "msg/ColorInfo.msg"
  "msg/ColorsInfo.msg"
  "srv/SetColorDetectParam.srv"
)

ament_export_dependencies(rosidl_default_runtime)
ament_package()
