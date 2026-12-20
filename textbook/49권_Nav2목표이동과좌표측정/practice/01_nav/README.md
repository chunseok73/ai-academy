# 49권 · 10 실습 78 직접 만들기: my_patrol.py

좌표 파일의 여러 곳을 **차례로 돌고 결과를 정리하는** 노드를 만듭니다. 수업 12/01의 운반 작업(vllm_navigation_transport)처럼, 이름으로 목표를 고르고 실패하면 건너뛰는 프로그램입니다.

## 사용법
```
python3 my_patrol.py 좌표파일.json 이름1 이름2 ...
```
좌표 파일은 수업 기록 틀과 같은 JSON입니다: `{"origin": [0.0, 0.0, 0.0, 0.0, 0.0], "red cube": [0.25, -0.7, 0.0, 0.0, 0.0]}`

## 조건
1. 파일 이름은 `my_patrol.py`, 이 폴더(01_nav)에 만듭니다. 노드 이름은 `my_patrol`.
2. `/navigate_to_pose`(nav2_msgs/action/NavigateToPose) 액션 클라이언트로 이름 순서대로 하나씩 보내고, 끝날 때까지 기다린 뒤 다음으로 갑니다. frame_id는 `map`, 방향은 yaw(도)로 z, w를 계산합니다.
3. 목표마다 한 줄을 출력합니다.
   - 도착하면 `도착: red cube`
   - 실패(ABORTED)하면 `실패: red cube`
   - 좌표 파일에 없는 이름이면 보내지 않고 `없음: red cube`
4. 마지막 줄에 `완료 2/4` (도착한 수 / 이름 수)를 출력합니다.

## 실행과 확인
- Ubuntu 창 두 개(모두 `source ros_env.sh`): 터미널 2 `ros2 launch navigation.launch.py`, 터미널 1에서 2D Pose Estimate(10 실습 72의 /initialpose 명령) 후 `python3 my_patrol.py ...`
- Windows에서 확인: `py 78_make_it_check.py` (다른 파일은 `py 78_make_it_check.py 파일.py`). 확인 스크립트가 좌표 파일을 만들고 Nav2를 켜서 실행합니다.

## 힌트
- 10 실습 75의 nav_tour.py의 go 함수와 같은 순서입니다: send_goal_async → 받아들였는지 → get_result_async → 상태.
- 상태 번호는 `action_msgs.msg.GoalStatus.STATUS_SUCCEEDED`(4)와 `STATUS_ABORTED`(6)입니다.
