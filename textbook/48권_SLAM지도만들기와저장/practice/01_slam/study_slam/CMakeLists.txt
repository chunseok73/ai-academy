cmake_minimum_required(VERSION 3.8)
project(study_slam)

find_package(ament_cmake REQUIRED)

# 빌드할 때 maps 폴더를 install/study_slam/share/study_slam/maps 로 복사 (수업 slam 패키지와 같은 방식)
install(DIRECTORY maps DESTINATION share/${PROJECT_NAME})

ament_package()
