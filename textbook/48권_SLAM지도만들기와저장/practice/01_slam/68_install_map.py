# 48권 · 10 실습 68 지도를 새로 저장했는데 왜 옛 지도가 열릴까 (수업 12/03 md5sum과 colcon build)
from ros_lib import show

show([
    "P=$(pwd) && rm -rf $STUDY_WS && mkdir -p $STUDY_WS/src && cp -r study_slam $STUDY_WS/src/ && cd $STUDY_WS",
    "colcon build --packages-select study_slam 2>&1 | tail -2 && source install/setup.bash",
    "find install/study_slam/share/study_slam/maps",
    "md5sum src/study_slam/maps/map_01.pgm install/study_slam/share/study_slam/maps/map_01.pgm",
    "cp $P/saved_maps/map_study.pgm src/study_slam/maps/map_01.pgm && sed 's/map_study/map_01/' $P/saved_maps/map_study.yaml > src/study_slam/maps/map_01.yaml",
    "md5sum src/study_slam/maps/map_01.pgm install/study_slam/share/study_slam/maps/map_01.pgm",
    "colcon build --packages-select study_slam 2>&1 | tail -2",
    "md5sum src/study_slam/maps/map_01.pgm install/study_slam/share/study_slam/maps/map_01.pgm",
    "grep origin $(ros2 pkg prefix study_slam)/share/study_slam/maps/map_01.yaml",
])
