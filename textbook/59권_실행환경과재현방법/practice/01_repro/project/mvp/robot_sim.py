# 59권(58권에서 가져옴) · 가짜 로봇: 진짜 로봇 대신 계획을 '실행한 척'하고 걸린 시간을 돌려줌 (53권 시뮬레이션의 아주 작은 판)
import random

SECONDS = {"move": 25.0, "pick": 20.0, "place": 8.0, "say": 2.0}   # 56권 11 실습 22의 가정


class FakeRobot:
    def __init__(self, pick_success=1.0, seed=0):
        self.pick_success = pick_success          # 집기 성공 확률 (N-04: 0.8 이상이어야 함)
        self.rng = random.Random(seed)
        self.stopped = False
        self.log = []

    def estop(self):
        self.stopped = True

    def run(self, steps):
        """-> (성공 여부, 걸린 초). 집기를 실패하거나 비상 정지면 그 자리에서 멈춤"""
        total = 0.0
        for s in steps:
            if self.stopped:
                self.log.append("비상 정지로 멈춤")
                return False, total
            total += SECONDS[s["action"]]
            if s["action"] == "pick" and self.rng.random() >= self.pick_success:
                self.log.append(f"{s['target']} 집기 실패")
                return False, total
            self.log.append(f"{s['action']} {s['target']}")
        return True, total
