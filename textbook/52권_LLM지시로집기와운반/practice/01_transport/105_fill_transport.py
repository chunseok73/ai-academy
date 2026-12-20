# 52권 · 10 실습 105 빈칸 채우기: 운반에 쓰는 작은 함수들
# 밑줄 빈칸 여섯 곳을 채웁니다. 확인: py 105_fill_check.py  (ROS·Ollama 없이 Windows의 파이썬으로 됨)
import ast
import math

V_MAX = 0.1


def yaw_to_zw(yaw_deg):
    """방향(도) -> /nav_goal의 orientation z, w (수업 12/02 soo_pose_now.py)"""
    h = math.radians(yaw_deg) / ____                                         # (1)
    return round(math.sin(h), 4), round(math.cos(h), 4)


def speed(err, P=0.0008):
    """픽셀 차이 -> 직진 속도. -V_MAX~V_MAX로 자름 (수업 automatic_pick linear_pid)"""
    return max(-V_MAX, ____(V_MAX, P * err))                               # (2)


def should_stop(errs, d_y=15, hold=3):
    """최근 차이들(errs)의 마지막 hold개가 모두 d_y 안이면 True"""
    last = errs[-hold:]
    return len(last) == hold and all(abs(e) <= ____ for e in last)          # (3)


def call_parts(call):
    """"pick('red cube')" -> ("pick", "red cube"). 모양이 다르면 None"""
    try:
        node = ast.parse(call, mode="eval").body
    except SyntaxError:
        return None
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and len(node.args) == 1 \
            and isinstance(node.args[0], ast.____):                    # (4)
        return node.func.id, node.args[0].value
    return None


def goal_job(n):
    """수업 12/02 /nav_goal: n번째 목표(1부터)에 도착하면 할 일. 홀수는 집기, 짝수는 놓기"""
    return "pick" if n % 2 == ____ else "place"                               # (5)


def nav_goal_cmd(x, y, yaw_deg):
    z, w = yaw_to_zw(yaw_deg)
    return ("ros2 topic pub --once /nav_goal geometry_msgs/msg/PoseStamped "
            f'"{{header: {{frame_id: map}}, pose: {{position: {{x: {x}, y: {y}}}, orientation: {{z: {z}, w: {____}}}}}}}"')   # (6)
