# 52권 · 10 실습 106 해답 예: my_plan.py
# LLM이 만든 운반 계획(지도용: move -> pick -> move -> place)을 로봇에 보내기 전에 차례대로 따라가 보며 검사
import ast
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "01_transport"))   # positions.py를 찾게 (01_transport에 두면 필요 없음)
from positions import POSITIONS


def parts(call):
    try:
        node = ast.parse(call, mode="eval").body
    except SyntaxError:
        return None
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and len(node.args) == 1
            and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)):
        return node.func.id, node.args[0].value
    return None


def check(actions):
    """돌려줌: (None, 이동 횟수, 거리) 또는 (틀린 동작, 이유)"""
    at, holding, moves, dist = "origin", None, 0, 0.0
    for call in actions:
        p = parts(call)
        if p is None or p[0] not in ("move", "pick", "place"):
            return call, "모르는 동작"
        name, where = p
        if where not in POSITIONS:
            return call, "모르는 곳"
        if name == "move":
            dist += math.dist(POSITIONS[at][:2], POSITIONS[where][:2])
            at, moves = where, moves + 1
        elif at != where:
            return call, f"{where} 앞이 아님"
        elif name == "pick":
            if holding:
                return call, "이미 들고 있음"
            holding = where
        else:
            if not holding:
                return call, "든 것이 없음"
            holding = None
    if holding:
        return "끝", f"{holding}를 든 채로 끝남"
    return None, moves, dist


lines = [ln for ln in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if ln.strip()]
good = bad = 0
for i, ln in enumerate(lines, 1):
    try:
        actions = [str(a) for a in json.loads(ln)["action"]]
    except (ValueError, KeyError, TypeError):
        print(f"{i}: 읽을 수 없음")
        bad += 1
        continue
    if not actions:
        print(f"{i}: 할 일 없음")
        continue
    r = check(actions)
    if r[0] is None:
        good += 1
        print(f"{i}: 좋음 이동 {r[1]}번, 거리 {r[2]:.2f} m")
    else:
        bad += 1
        print(f"{i}: 틀림 {r[0]} ({r[1]})")
print(f"좋음 {good}개, 틀림 {bad}개")
