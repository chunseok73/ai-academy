# 11 실습 53 · 시연 순서표: 단계별 시간, 실패할 확률과 대비책, 같은 표로 영상 챕터 만들기
# 성공 확률은 교재의 가정값입니다. 여러분은 리허설에서 잰 값으로 바꿉니다.
import random

# (단계, 걸리는 초, 성공 확률, 실패하면)
STEPS = [
    ("문제 소개와 화면 보여 주기", 40, 1.00, "-"),
    ("로봇에게 '물 한 병 가져와' 말하기", 10, 0.90, "화면 입력 칸에 글로 입력"),
    ("LLM 계획과 검사 결과 보여 주기", 15, 0.95, "미리 찍은 화면 캡처"),
    ("로봇이 선반으로 이동", 25, 0.95, "다시 보내기(한 번)"),
    ("물건 집기", 20, 0.70, "다시 집기(한 번), 그래도 안 되면 영상"),
    ("포장대로 가서 놓기", 33, 0.95, "다시 보내기(한 번)"),
    ("비상 정지 단추 누르기", 10, 0.98, "-"),
    ("결과 화면(DB 기록, 걸린 시간)", 30, 1.00, "-"),
]
RETRY = {"로봇에게 '물 한 병 가져와' 말하기", "로봇이 선반으로 이동", "물건 집기", "포장대로 가서 놓기"}
LIMIT = 4 * 60                                          # 시연에 쓸 수 있는 시간(교재 예시 4분)


def one_demo(rng):
    """한 번의 시연 -> (끝까지 갔나, 걸린 초)"""
    t = 0
    for name, sec, p, _ in STEPS:
        tries = 2 if name in RETRY else 1
        for k in range(tries):
            t += sec
            if rng.random() < p:
                break
        else:
            return False, t
    return True, t


total = sum(s[1] for s in STEPS)
print(f"계획한 시간 {total}초 / 쓸 수 있는 시간 {LIMIT}초")
ideal = 1.0
for name, sec, p, backup in STEPS:
    ideal *= p
print(f"다시 하기 없이 한 번에 끝까지 갈 확률: {ideal:.0%}")

rng = random.Random(42)
runs = [one_demo(rng) for _ in range(2000)]
ok = [t for good, t in runs if good]
over = sum(1 for t in ok if t > LIMIT)
print(f"한 번씩 다시 하기를 넣은 2000번 모의 시연: 끝까지 {len(ok) / len(runs):.0%}, "
      f"그중 {LIMIT}초 넘김 {over}번, 가장 오래 {max(ok)}초")
weakest = min(STEPS, key=lambda s: s[2])
print(f"가장 약한 단계: {weakest[0]} (성공 {weakest[2]:.0%}) -> 대비책: {weakest[3]}")

print("\n영상 챕터 (유튜브 설명란에 붙임: 첫 줄은 0:00이어야 함)")
t = 0
for name, sec, p, backup in STEPS:
    print(f"{t // 60}:{t % 60:02d} {name}")
    t += sec
