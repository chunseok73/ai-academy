# 50권 · 10 실습 84 LLM 답 검사기: { } 꺼내기 -> 함수 모양 검사 -> 허용 목록 -> 범위 -> 속도 벡터 [x, y, z, t]
# LLM의 답은 "글자"일 뿐입니다. 그대로 실행(eval)하지 않고, 정해 둔 모양과 범위에 맞는 것만 움직임으로 바꿉니다.
import ast
import json
import math

SPEED = 0.2                     # m/s   (수업 llm_control_move의 앞뒤 기본 속도 x 0.2)
TURN = 1.0                      # rad/s (수업 회전 기본 속도 z 1.0)
LIMIT = {"forward": 2.0, "back": 2.0,                # m: 한 번에 2 m까지
         "go_seconds": 10.0, "back_seconds": 10.0,   # 초: 10초까지
         "turn_left": 360.0, "turn_right": 360.0}    # 도: 한 바퀴까지
ALLOWED = set(LIMIT)            # 허용 목록 (수업 ALLOWED = {'forward', 'back', 'turn_left', 'turn_right', 'track'})


def parse_reply(text):
    """LLM 답에서 { ... }를 꺼내 dict로. JSON이 아니면 파이썬 글자(작은따옴표)로도 읽어 봄. 못 읽으면 None"""
    if "{" not in text:
        return None
    s = text[text.find("{"): text.rfind("}") + 1]                  # 수업: result[result.find('{'):result.rfind('}')+1]
    for read in (json.loads, ast.literal_eval):                     # ast.literal_eval: 글자를 '값'으로만 읽음 (코드는 실행 안 함)
        try:
            d = read(s)
            if isinstance(d, dict):
                return d
        except (ValueError, SyntaxError):
            pass
    return None


def split_call(call):
    """'turn_left(90)' -> ('turn_left', [90]). 이름(값, ...) 모양이 아니거나 값이 숫자·글자 그대로가 아니면 None"""
    try:
        node = ast.parse(str(call), mode="eval").body                # 실행하지 않고 문법 나무로만 나눔
    except SyntaxError:
        return None
    if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name) or node.keywords:
        return None
    if not all(isinstance(a, ast.Constant) for a in node.args):      # 값 자리에 계산·함수 호출이 있으면 안 됨
        return None
    return node.func.id, [a.value for a in node.args]


def to_vector(name, v):
    """함수 하나 -> 수업 llm_control_move의 [x, y, z, t] (앞뒤 m/s, 옆 m/s, 회전 rad/s, 초)"""
    if name == "forward":
        return [SPEED, 0.0, 0.0, round(v / SPEED, 2)]
    if name == "back":
        return [-SPEED, 0.0, 0.0, round(v / SPEED, 2)]
    if name == "go_seconds":
        return [SPEED, 0.0, 0.0, round(v, 2)]
    if name == "back_seconds":
        return [-SPEED, 0.0, 0.0, round(v, 2)]
    if name == "turn_left":
        return [0.0, 0.0, TURN, round(math.radians(v) / TURN, 2)]
    return [0.0, 0.0, -TURN, round(math.radians(v) / TURN, 2)]      # turn_right


def check(call):
    """돌려줌: ("실행", [x, y, z, t]) 또는 ("막음", 이유)"""
    parts = split_call(call)
    if parts is None:
        return "막음", "모양이 틀림"
    name, args = parts
    if name not in ALLOWED:
        return "막음", "모르는 동작"
    if len(args) != 1 or type(args[0]) not in (int, float):
        return "막음", "모양이 틀림"
    v = float(args[0])
    if not 0 < v <= LIMIT[name]:
        return "막음", "범위 밖"
    return "실행", to_vector(name, v)


def plan(text):
    """LLM 답 한 개 -> (대답 또는 None, [(동작 글자, "실행"/"막음", 벡터 또는 이유), ...])"""
    d = parse_reply(text)
    if d is None:
        return None, []
    acts = d.get("action") or []
    if not isinstance(acts, list):
        acts = [acts]
    return str(d.get("response", "")), [(str(a), *check(a)) for a in acts]
