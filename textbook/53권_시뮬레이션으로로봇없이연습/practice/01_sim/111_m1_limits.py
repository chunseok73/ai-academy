# 10 실습 111 · 시뮬레이터가 막아 주는 것: 잘못된 명령, 어긋난 큐브, 순서가 틀린 명령
import subprocess
import sys
from pathlib import Path

from m1_lib import load_engine, play

engine = load_engine()


def trial(name, job):
    lab = engine.Lab()
    try:
        job(lab)
        log, _ = play(lab)
        print(f"[{name}] 마지막 단계: {log[-1][1]} ({log[-1][0]:.2f}초)  사건 {lab.state()['events']}")
    except ValueError as e:
        print(f"[{name}] 거절: {e}")


trial("정상", lambda lab: lab.action(["pick"]))
trial("초록 큐브", lambda lab: lab.action(engine.decode('{"action": ["pick(\'green cube\')"]}')))
trial("놓기 먼저", lambda lab: lab.action(["place"]))
trial("action 없음", lambda lab: lab.action(engine.decode('{"response": "test"}')))


def moved(lab, d):
    lab.cube[1] += d                            # 큐브를 옆으로 d m 옮겨 두고 집기
    lab.action(["pick"])


for d in (0.004, 0.008, 0.012, 0.04):
    trial(f"큐브 {d * 100:.1f} cm 어긋남", lambda lab, d=d: moved(lab, d))
trial("너무 빠른 속도", lambda lab: lab.move([1.0, 0, 0], 2))
trial("13초 동안", lambda lab: lab.move([0.1, 0, 0], 13))

# M1 연습장에 들어 있는 자체 시험(lab/selftest.py)도 실행: 화면·ROS 없이 엔진만으로 assert 확인 (10 실습 116에서 직접 만들어 봄)
lab = Path(engine.__file__).parent
r = subprocess.run([sys.executable, "-X", "utf8", str(lab / "selftest.py")], capture_output=True, text=True,
                   encoding="utf-8", cwd=lab)
print("M1 자체 시험:", (r.stdout + r.stderr).strip())
