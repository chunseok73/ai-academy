# 52권 · LLM 답 읽기와 검사 (ROS 없이도 씀: 운반 노드와 10 실습 103이 함께 씀, 50권 10 실습 84와 같은 생각)
import ast
import json

from positions import POSITIONS


def read_json(text):
    s = text[text.find("{"): text.rfind("}") + 1]
    for read in (json.loads, ast.literal_eval):
        try:
            return read(s)
        except (ValueError, SyntaxError):
            pass
    return None


def split_call(call):
    """"pick('red cube')" -> ("pick", "red cube"). 모양이 다르면 None (50권 10 실습 84)"""
    try:
        node = ast.parse(call, mode="eval").body
    except SyntaxError:
        return None
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and len(node.args) == 1
            and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str)):
        return node.func.id, node.args[0].value
    return None


def why_bad(call):
    """허용하지 않는 동작이면 이유, 괜찮으면 None"""
    p = split_call(call)
    if p is None:
        return "모양이 틀림"
    name, where = p
    if name not in ("move", "pick", "place"):
        return "모르는 동작"
    if where not in POSITIONS:
        return "모르는 곳"
    if name == "pick" and not where.endswith("cube") or name == "place" and not where.endswith("box"):
        return "큐브만 집고 상자에만 놓음"
    return None
