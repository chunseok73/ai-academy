# 44권 · 10 실습 33 직접 만들기: my_arm_guard.py

수업 11/26의 "고장 방지(관절 범위, 속도 상한)"를 **별도의 노드**로 만듭니다. 화면(패드)이나 LLM이 보낸 명령을 바로 팔에 보내지 않고, 이 노드가 먼저 검사해서 고친 명령만 팔에 전달합니다.

## 조건
1. 파일 이름은 `my_arm_guard.py`, 이 폴더(02_servo)에 만듭니다. 노드 이름은 `my_arm_guard`.
2. `/study_arm/request`(study_servo_msgs/msg/ServosPosition)를 구독하고, 고친 명령을 `/study_arm/set_position`에 발행합니다.
3. 규칙 (연습용 팔의 한계보다 더 좁게):
   - 쓸 수 있는 번호와 범위: 1번 200~800, 10번 200~600. 다른 번호는 빼고 보냅니다.
   - 범위 밖 위치는 가장 가까운 끝값으로 바꿉니다 (예: 1번 900 → 800).
   - duration이 0.5초보다 짧으면 0.5초로 바꿉니다.
   - 남는 번호가 하나도 없으면 보내지 않습니다.
4. 요청마다 한 줄 출력: 그대로 보낼 때 `통과: ...`, 고쳤을 때 `고침: ...`, 안 보낼 때 `막음: ...`
5. Ctrl+C로 끝날 때까지 계속 받습니다.

## 실행과 확인
- Ubuntu 창 세 개(모두 `source ros_env.sh`): 터미널 2 `python3 fake_arm.py`, 터미널 3 `python3 my_arm_guard.py`, 터미널 1에서 `/study_arm/request`로 명령 보내기
- Windows에서 확인: `py 33_make_it_check.py` (다른 파일은 `py 33_make_it_check.py 파일.py`)

## 힌트
- 구독과 발행을 한 노드에: 받는 함수 안에서 새 ServosPosition을 만들어 publish 합니다.
- `min(max(값, 아래), 위)` 로 범위 안에 넣습니다.
