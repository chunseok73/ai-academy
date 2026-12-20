# 43권 · 10 실습 21 직접 만들기: my_scan_watch.py

연습용 라이다(fake_scan.py)의 /scan 토픽을 구독해서, 메시지를 받을 때마다 **가장 가까운 물체의 거리와 각도**를 한 줄로 출력하는 노드를 만듭니다.

## 조건
1. 파일 이름은 `my_scan_watch.py`, 이 폴더(02_topic)에 만듭니다.
2. 노드 이름은 `my_scan_watch`, 토픽은 `/scan`, 메시지 형식은 `sensor_msgs/msg/LaserScan` 입니다.
3. `range_min < 거리 < range_max` 인 칸만 씁니다 (0.0, inf 같은 못 잰 칸은 뺌).
4. 가장 가까운 칸의 번호 i로 각도를 구합니다: `angle_min + i * angle_increment` (rad) → 도(degree)로 바꿈.
5. 출력 모양: `가장 가까운 거리: 0.62 m, 각도: 0.0도`
6. 거리가 0.5 m보다 가까우면 줄 끝에 ` → 멈춤!` 을 붙입니다.
7. 메시지 **5개**를 출력하면 스스로 끝납니다.

## 실행과 확인
- Ubuntu 창 두 개(모두 `source ros_env.sh`): 터미널 2 `python3 fake_scan.py`, 터미널 1 `python3 my_scan_watch.py`
- Windows에서 확인: `py 21_make_it_check.py` (다른 파일은 `py 21_make_it_check.py 파일.py`)

## 힌트
- 수업 nearest.py의 `v = [r for r in m.ranges if ...]` 는 거리만 남기므로 칸 번호를 잃습니다. `enumerate(m.ranges)` 를 쓰세요.
- `math.degrees(라디안)`, 끝내기는 nearest.py의 `while ... count < LIMIT: rclpy.spin_once(n)` 처럼.
