# 50권 · 10 실습 86 빈칸 채우기: 음성 명령 계산 함수
# 밑줄 빈칸 다섯 곳을 채웁니다. 확인: py 86_fill_check.py  (ROS·Ollama·Whisper 없이 Windows의 파이썬으로 됨)
import ast
import json
import math

SPEED = 0.2      # m/s
TURN = 1.0       # rad/s


def take_json(text):
    """LLM 답에서 첫 { 부터 마지막 } 까지를 꺼내 dict로. 없거나 못 읽으면 None"""
    if "{" not in text:
        return None
    s = text[text.find("{"): text.rfind("}") + ____]                                # (1)
    for read in (json.loads, ast.literal_eval):
        try:
            return read(s)
        except (ValueError, SyntaxError):
            pass
    return None


def call_parts(call):
    """'turn_left(90)' -> ('turn_left', [90.0]). 이름(숫자...) 모양이 아니면 None"""
    try:
        node = ast.parse(call, mode="eval").body
    except SyntaxError:
        return None
    if not isinstance(node, ast.____) or not isinstance(node.func, ast.Name):          # (2)
        return None
    if not all(isinstance(a, ast.Constant) and type(a.value) in (int, float) for a in node.args):
        return None
    return node.func.id, [float(a.value) for a in node.args]


def meters_to_vector(m):
    """앞으로 m 미터 -> [x, y, z, t] (0.2 m/s로 몇 초)"""
    return [SPEED, 0.0, 0.0, round(m / ____, 2)]                                     # (3)


def degrees_to_vector(deg):
    """왼쪽으로 deg도 -> [x, y, z, t] (1.0 rad/s로 몇 초)"""
    return [0.0, 0.0, TURN, round(math.____(deg) / TURN, 2)]                          # (4)


def has_wake(buf, wake=bytes.fromhex("aa550300fb")):
    """받은 바이트를 모아 둔 buf 안에 웨이크워드 신호가 있나"""
    return buf.find(wake) >= ____                                                     # (5)
