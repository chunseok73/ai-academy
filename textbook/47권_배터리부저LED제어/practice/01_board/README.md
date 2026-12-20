# 47권 · 10 실습 61 직접 만들기: my_battery_light.py

배터리 전압을 **RGB LED 색**으로 보여 주는 노드를 만듭니다. 로봇을 보기만 해도 충전할 때인지 알 수 있게 하는 상태 표시등입니다.

## 조건
1. 파일 이름은 `my_battery_light.py`, 이 폴더(01_board)에 만듭니다. 노드 이름은 `my_battery_light`.
2. `/study_board/battery`(std_msgs/msg/UInt16, mV)를 구독하고, **최근 5개의 평균**으로 판단합니다.
3. 색: 평균 7600 mV 이상 초록(0, 255, 0), 7000 이상 7600 미만 노랑(255, 255, 0), 7000 미만 빨강(255, 0, 0).
4. **색이 바뀔 때만** `/study_board/set_rgb`(study_board_msgs/msg/RGBStates)에 index 1과 2를 같은 색으로 발행하고, `색: 초록 (7.85 V)`처럼 한 줄 출력합니다(평균 전압, 소수 둘째 자리). 처음 받은 값으로 정한 색도 한 번 발행합니다.
5. 빨강으로 바뀔 때는 `/study_board/set_buzzer`(BuzzerState)에 `freq 1900, on_time 0.1, off_time 0.1, repeat 3`을 한 번 보냅니다.
6. Ctrl+C로 끝날 때까지 계속 받습니다.

## 실행과 확인
- Ubuntu 창 두 개(모두 `source ros_env.sh`): 터미널 2 `python3 fake_board.py --ros-args -p start_mv:=7900 -p drain:=100.0 -p battery_hz:=5.0`, 터미널 1 `python3 my_battery_light.py`
- Windows에서 확인: `py 61_make_it_check.py` (다른 파일은 `py 61_make_it_check.py 파일.py`)

## 힌트
- `collections.deque(maxlen=5)`에 넣으면 최근 5개만 남습니다.
- 지금 색을 함수 밖 변수에 두고, 새 색과 다를 때만 발행합니다.
