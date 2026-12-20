# 10 실습 115 확인: 채운 파일의 my_step, my_wheels를 sim_lib과 비교   사용: py 115_fill_check.py [파일]
import importlib.util
import sys
from pathlib import Path

from sim_lib import step, wheel_speeds

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("115_fill_sim.py"))
try:
    spec = importlib.util.spec_from_file_location("filled", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except (SyntaxError, NameError) as e:
    sys.exit(f"아직 채우지 않은 빈칸이 있습니다 ({type(e).__name__}, {e.lineno if hasattr(e, 'lineno') else ''}번째 줄 근처)")


def same(a, b):
    return all(abs(x - y) < 1e-9 for x, y in zip(a, b))


def course(f, v, n=50, dt=0.02):
    pose = (0.3, -0.2, 0.4)
    for _ in range(n):
        pose = f(pose, *v, dt)
    return pose


checks = [("직진이 sim_lib과 같다", lambda: same(course(m.my_step, (0.1, 0, 0)), course(step, (0.1, 0, 0)))),
          ("옆걸음이 sim_lib과 같다", lambda: same(course(m.my_step, (0, 0.1, 0)), course(step, (0, 0.1, 0)))),
          ("전진하며 좌회전이 sim_lib과 같다", lambda: same(course(m.my_step, (0.1, 0.05, 0.5)), course(step, (0.1, 0.05, 0.5)))),
          ("큰 조각(dt=0.5)도 sim_lib과 같다", lambda: same(course(m.my_step, (0.1, 0, 0.5), 8, 0.5), course(step, (0.1, 0, 0.5), 8, 0.5))),
          ("옆걸음 바퀴 부호 (-, +, +, -)", lambda: [w > 0 for w in m.my_wheels(0, 0.1, 0)] == [False, True, True, False]),
          ("여러 속도의 바퀴 값이 sim_lib과 같다", lambda: all(same(m.my_wheels(*v), wheel_speeds(*v))
                                                     for v in ((0.1, 0, 0), (0, 0.1, 0), (0, 0, 0.5), (0.1, -0.05, 0.3))))]
ok = 0
for name, f in checks:
    try:
        good = bool(f())
    except Exception as e:  # 계산 중 오류도 틀린 것으로
        good, name = False, f"{name} ({type(e).__name__})"
    ok += good
    print(("통과 " if good else "다시 ") + name)
print(f"{ok}/{len(checks)} 통과")
