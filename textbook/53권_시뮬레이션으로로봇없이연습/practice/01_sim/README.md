# 10 실습 116 · 시뮬레이터 자체 시험(my_selftest.py) 직접 만들기

M1 연습장에는 `lab/selftest.py`가 있습니다. 화면도 ROS도 없이 엔진만 돌려서 "집기 → 운반 → 상자 안"이 맞는지 `assert`로 확인하는 파일입니다. 이번에는 이 교재의 `sim_lib.py`를 시험하는 **my_selftest.py**를 01_sim 폴더에 직접 만듭니다.

## 만들 것 (assert 여섯 개 이상)

1. 0.1 m/s로 1초 직진(`run([((0.1, 0, 0), 1.0)])`)하면 x는 0.1 m(1 mm 안), y는 0
2. 0.1 m/s로 1초 왼쪽 옆걸음하면 y가 +0.1 m이고 방향은 그대로
3. 0.5 rad/s로 pi초 제자리 회전하면 방향이 90도(0.5도 안)이고 자리는 그대로
4. `wheel_speeds(0, 0.1, 0)`의 부호가 (-, +, +, -)
5. 아무 속도 v나 `body_speed(wheel_speeds(*v))`로 되돌리면 v와 같다
6. 0.1 m/s로 가며 0.5 rad/s로 4초 돌면, 원의 공식 x = V/W·sin(WT), y = V/W·(1 − cos(WT))와 1 mm 안으로 같다

모두 통과하면 `PASS`로 시작하는 한 줄을 출력합니다. 하나라도 틀리면 `assert`가 멈추게(오류) 둡니다.

## 확인 방법

```
py 116_make_it_check.py                     (01_sim 폴더의 my_selftest.py를 확인)
```

확인 스크립트는 여러분의 시험을 **맞는 sim_lib**으로 한 번, **일부러 고장 낸 sim_lib 네 가지**로 한 번씩 실행합니다. 좋은 시험은 맞는 것에는 통과하고 고장 난 것에는 멈춰야 합니다.

## 힌트

- `from math import cos, degrees, pi, sin` 과 `from sim_lib import body_speed, run, wheel_speeds`
- 가까운지 보기: `assert abs(x - 0.1) < 0.001`
- run이 돌려주는 것은 지나간 자리 목록이므로 마지막 자리는 `run(...)[-1]`
