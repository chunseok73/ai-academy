# 59권(58권에서 가져옴) · 계획 검사 (55권 F-03, F-04와 수업 11/26 시험에서 나온 새 요구사항)
ACTIONS = {"move", "pick", "place", "say"}
PLACES = {"선반 A", "선반 B", "선반 C", "포장대", "충전 자리"}
COLORS = {"빨강", "초록", "파랑"}
MAX_STEPS = 8


def check_plan(steps):
    """steps: [{"action": ..., "target": ...}, ...] -> 문제 목록(빈 목록이면 통과)"""
    if not isinstance(steps, list) or not steps:
        return ["계획이 비어 있음"]
    if len(steps) > MAX_STEPS:
        return [f"단계가 {MAX_STEPS}개보다 많음"]
    problems = []
    holding = False
    for i, s in enumerate(steps, 1):
        if not isinstance(s, dict):
            problems.append(f"{i}단계: 모양이 dict가 아님")
            continue
        action, target = s.get("action"), s.get("target")
        if action not in ACTIONS:
            problems.append(f"{i}단계: 모르는 동작 {action}")
        elif action == "move" and target not in PLACES:
            problems.append(f"{i}단계: 모르는 장소 {target}")
        elif action == "pick":
            if target not in COLORS:
                problems.append(f"{i}단계: 모르는 색 {target}")
            if holding:
                problems.append(f"{i}단계: 이미 들고 있는데 또 집음")
            holding = True
        elif action == "place":
            if not holding:
                problems.append(f"{i}단계: 들고 있지 않은데 놓음")
            holding = False
    if holding:
        problems.append("끝날 때 아직 들고 있음")
    return problems
