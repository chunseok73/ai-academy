# 50권 · 10 실습 87 해답: my_guard.py
import ast
import json
import math
import sys
from pathlib import Path

LIMIT = {"forward": 2.0, "back": 2.0, "turn_left": 360.0, "turn_right": 360.0}


def take_json(text):
    if "{" not in text:
        return None
    s = text[text.find("{"): text.rfind("}") + 1]
    for read in (json.loads, ast.literal_eval):
        try:
            d = read(s)
            if isinstance(d, dict):
                return d
        except (ValueError, SyntaxError):
            pass
    return None


def parts(call):
    try:
        node = ast.parse(call, mode="eval").body
    except SyntaxError:
        return None
    if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name) or node.keywords:
        return None
    if not all(isinstance(a, ast.Constant) for a in node.args):
        return None
    return node.func.id, [a.value for a in node.args]


def vector(name, v):
    if name == "forward":
        return [0.2, 0.0, 0.0, round(v / 0.2, 2)]
    if name == "back":
        return [-0.2, 0.0, 0.0, round(v / 0.2, 2)]
    t = round(math.radians(v) / 1.0, 2)
    return [0.0, 0.0, 1.0 if name == "turn_left" else -1.0, t]


done, blocked, total = 0, 0, 0.0
lines = [ln for ln in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if ln.strip()]
for i, line in enumerate(lines, 1):
    d = take_json(line)
    if d is None:
        print(f"{i}: 읽을 수 없음")
        continue
    acts = d.get("action") or []
    if not acts:
        print(f'{i}: 동작 없음, 대답 "{d.get("response", "")}"')
    for a in acts:
        a = str(a)
        p = parts(a)
        if p is None:
            why = "모양이 틀림"
        elif p[0] not in LIMIT:
            why = "모르는 동작"
        elif len(p[1]) != 1 or type(p[1][0]) not in (int, float):
            why = "모양이 틀림"
        elif not 0 < p[1][0] <= LIMIT[p[0]]:
            why = "범위 밖"
        else:
            vec = vector(p[0], float(p[1][0]))
            done, total = done + 1, total + vec[3]
            print(f"{i}: 실행 {a} -> {vec}")
            continue
        blocked += 1
        print(f"{i}: 막음 {a} ({why})")
print(f"실행 {done}개, 막음 {blocked}개, 움직이는 시간 {total:.1f}초")
