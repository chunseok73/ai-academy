# 11 실습 40 · 빈칸 채우기: 계획 검사기(mvp/checker.py)를 가리고 다시 쓰기
# ____ 여섯 곳을 채운 뒤  py 40_fill_check.py  로 확인합니다. (36의 시험이 이 함수에도 그대로 쓰임)
ACTIONS = {"move", "pick", "place", "say"}
PLACES = {"선반 A", "선반 B", "선반 C", "포장대", "충전 자리"}
COLORS = {"빨강", "초록", "파랑"}
MAX_STEPS = 8


def check_plan(steps):
    if not isinstance(steps, list) or ____ steps:                       # (1) 비어 있으면
        return ["계획이 비어 있음"]
    if len(steps) ____ MAX_STEPS:                                        # (2)
        return [f"단계가 {MAX_STEPS}개보다 많음"]
    problems = []
    holding = False
    for i, s in ____(steps, 1):                                          # (3) 번호를 1부터 함께
        if not isinstance(s, dict):
            problems.append(f"{i}단계: 모양이 dict가 아님")
            continue
        action, target = s.get("action"), s.get("target")
        if action not in ACTIONS:
            problems.append(f"{i}단계: 모르는 동작 {action}")
        elif action == "move" and target not in ____:                    # (4)
            problems.append(f"{i}단계: 모르는 장소 {target}")
        elif action == "pick":
            if target not in COLORS:
                problems.append(f"{i}단계: 모르는 색 {target}")
            if holding:
                problems.append(f"{i}단계: 이미 들고 있는데 또 집음")
            holding = ____                                               # (5)
        elif action == "place":
            if not holding:
                problems.append(f"{i}단계: 들고 있지 않은데 놓음")
            holding = False
    if ____:                                                             # (6)
        problems.append("끝날 때 아직 들고 있음")
    return problems
