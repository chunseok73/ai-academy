# 44권 · 10 실습 32 빈칸 채우기: 수업 좌표로 Nav2 이동 명령 만들기
# 밑줄 빈칸 네 곳을 채웁니다. 확인: py 32_fill_check.py  (ROS 없이 Windows의 파이썬으로도 됨)
import math


def yaw_to_quat(yaw_deg):
    """방향(도) -> 쿼터니언 (z, w), 소수 넷째 자리"""
    half = math.radians(yaw_deg) / ____                                  # (1)
    return round(math.____(half), 4), round(math.cos(half), 4)           # (2) z


def quat_to_yaw(z, w):
    """쿼터니언 (z, w) -> 방향(도), 소수 첫째 자리 (바닥을 달리는 로봇)"""
    return round(math.degrees(2 * math.____(z, w)), 1)                   # (3)


def goal_cmd(x, y, yaw_deg):
    """수업 11/27 좌표 검증 명령 한 줄"""
    z, w = yaw_to_quat(yaw_deg)
    return ("ros2 action send_goal /navigate_to_pose nav2_msgs/action/NavigateToPose "
            f'"{{pose: {{header: {{frame_id: ____}}, pose: {{position: {{x: {x}, y: {y}}}, '     # (4) 지도 좌표계 이름
            f'orientation: {{z: {z}, w: {w}}}}}}}}}" --feedback')


if __name__ == "__main__":
    print(goal_cmd(1.2, 0.025, 2.8))
