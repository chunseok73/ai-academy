# 52권 · (49권 10 실습 74와 같음) 좌표 계산 도우미: 수업 기록 틀 [x, y, 0.0, 0.0, yaw(도)] <-> send_goal 명령의 orientation z, w
import math


def yaw_to_zw(yaw_deg):
    """방향(도) -> 쿼터니언 z, w (바닥에서 도는 로봇은 x, y가 0)"""
    h = math.radians(yaw_deg) / 2
    return round(math.sin(h), 4), round(math.cos(h), 4)


def goal_cmd(rec):
    """기록 [x, y, 0.0, 0.0, yaw] -> 수업 11/27의 send_goal 명령 (--feedback은 따로 붙임)"""
    z, w = yaw_to_zw(rec[4])
    return ("ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
            f'"{{pose: {{header: {{frame_id: map}}, pose: {{position: {{x: {rec[0]}, y: {rec[1]}}}, orientation: {{z: {z}, w: {w}}}}}}}}}"')
