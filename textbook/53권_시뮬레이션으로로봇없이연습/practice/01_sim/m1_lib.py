# 53권 · M1 연습장(M1-Lab) 엔진을 파이썬에서 직접 부르는 도우미
# M1-Lab 폴더는 수업 자료로 따로 받은 것입니다. 이 교재 ZIP에는 들어 있지 않습니다.
# 폴더 위치가 다르면 환경 변수 M1_LAB에 그 폴더(START-HERE.txt가 있는 곳)를 적고 실행합니다.
import os
import shlex
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent


def find_lab():
    """M1-Lab/lab 폴더를 찾아 돌려줌. 없으면 None"""
    places = [os.environ.get("M1_LAB", "")] + [str(p / "M1-Lab") for p in HERE.parents] + \
             [str(Path.home() / "LanderPi-M1-Lab"), str(Path.home() / "Downloads" / "M1-Lab")]
    for p in places:
        if p and (Path(p) / "lab" / "engine.py").exists():
            return Path(p) / "lab"
    return None


def load_engine():
    """M1-Lab의 engine 모듈을 불러옴 (없으면 안내하고 끝냄)"""
    lab = find_lab()
    if lab is None:
        print("M1-Lab 폴더를 찾지 못했습니다. 수업 자료의 M1-Lab을 풀고, 환경 변수 M1_LAB에 그 위치를 적어 주세요.")
        sys.exit(0)
    sys.path.insert(0, str(lab))
    import engine
    return engine


def class_data(line):
    """수업 명령 한 줄(ros2 topic pub ... "{data: '...'}")에서 data 글만 꺼냄
    bash가 인용부호를 푸는 방법(shlex) -> ros2가 메시지를 읽는 방법(YAML) 순서 그대로"""
    args = shlex.split(line)
    return yaml.safe_load(args[-1])["data"]


def play(lab, seconds=30, dt=0.02, every=None):
    """연습장을 dt초씩 진행. 단계 이름(phase)이 바뀔 때마다 (시각, 이름) 기록, 일이 끝나면 멈춤"""
    log, last, t, path = [], None, 0.0, []
    while t < seconds:
        lab.tick(dt)
        t += dt
        s = lab.state()
        path.append((t, *s["base"][:2], *s["cube"]))
        if s["phase"] != last:
            last = s["phase"]
            log.append((t, last))
        if not s["busy"]:
            break
    return log, path
