# 45권 · 10 실습 45 직접 만들기: my_tilt_alarm.py

수업 11/24에 로봇을 손으로 기울이며 IMU 값을 봤습니다. 이번에는 **로봇이 많이 기울면 알리는 노드**를 만듭니다. 팔을 뻗거나 경사로를 오를 때 넘어지기 전에 멈추는 데 쓰는 생각입니다.

## 조건
1. 파일 이름은 `my_tilt_alarm.py`, 이 폴더(02_camera_imu)에 만듭니다. 노드 이름은 `my_tilt_alarm`.
2. `/study_imu`(sensor_msgs/msg/Imu)를 구독합니다.
3. 받을 때마다 기울기(도)를 계산합니다: 위 방향(z)과 중력 방향 사이의 각도
   `기울기 = atan2(√(ax² + ay²), az)` 를 도로 바꾼 값 (ax, ay, az는 linear_acceleration)
4. 받을 때마다 기울기를 `/study_tilt`(std_msgs/msg/Float32)에 발행합니다.
5. 상태가 **바뀔 때만** 한 줄 출력합니다. 처음 상태는 정상이고, 처음에는 출력하지 않습니다.
   - 정상일 때 기울기가 15도보다 커지면 `경고: 기울기 15.3도` (소수 첫째 자리)
   - 경고일 때 기울기가 10도보다 작아지면 `정상: 기울기 9.8도`
   - 들어가는 값(15)과 나오는 값(10)을 다르게 두어, 15도 근처에서 잡음 때문에 경고와 정상이 번갈아 나오지 않게 합니다.
6. Ctrl+C로 끝날 때까지 계속 받습니다.

## 실행과 확인
- Ubuntu 창 세 개(모두 `source ros_env.sh`): 터미널 2 `python3 fake_imu.py`, 터미널 3 `python3 my_tilt_alarm.py`, 터미널 1 `ros2 topic echo /study_tilt`
- Windows에서 확인: `py 45_make_it_check.py` (다른 파일은 `py 45_make_it_check.py 파일.py`)

## 힌트
- 구독과 발행을 한 노드에: 받는 함수 안에서 `Float32(data=값)`을 publish 합니다. 기울기는 float()로 바꿔서 넣습니다.
- 지금 상태를 함수 밖의 변수(예: 딕셔너리 `state = {"warn": False}`)에 둡니다.
