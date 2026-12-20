# 45권 · 10 실습 39 카메라 토픽 확인 (수업 11/24 카메라 테스트 (1), 12/03 rgb0/image 확인)
from ros_lib import show

show([
    'ros2 topic list | grep -iE "camera|image"',
    "timeout -s INT 4 ros2 topic hz /study_cam/depth0/image_raw",
    "python3 cam_rate.py best_effort",
    "python3 cam_rate.py reliable",
    "ros2 topic info /study_cam/rgb0/image",
    "ros2 topic echo /study_cam/rgb0/image --once --no-arr",
    "ros2 topic echo /study_cam/depth0/image_raw --once --no-arr | grep -E 'height|width|encoding|step|data'",
    "timeout -s INT 4 ros2 topic bw /study_cam/rgb0/image | tail -2",
], bg=["python3 fake_camera.py"])
