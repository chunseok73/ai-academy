# 44권 · 10 실습 25 방향(yaw)과 쿼터니언 바꾸기, 수업 좌표 목록 만들기
# 바닥을 달리는 로봇은 roll, pitch가 0이므로 쿼터니언의 z, w 두 값만 쓰면 됨
import math


def yaw_to_quat(yaw_deg):
    """방향(도) -> 쿼터니언 (z, w)"""
    half = math.radians(yaw_deg) / 2
    return round(math.sin(half), 4), round(math.cos(half), 4)


def quat_to_yaw(z, w, x=0.0, y=0.0):
    """쿼터니언 -> 방향(도). 수업 soo_pose_now.py의 atan2 식"""
    yaw = math.atan2(2 * (w * z + x * y), 1 - 2 * (y * y + z * z))
    return round(math.degrees(yaw), 1)


def position_entry(name, x, y, yaw_deg):
    """수업 position_dict의 한 줄: "이름": [x, y, 0.0, 0.0, yaw(도)]"""
    return f'"{name}": [{x:.2f}, {y:.2f}, 0.0, 0.0, {yaw_deg:.1f}],'


if __name__ == "__main__":
    print("수업 11/27 red cube  yaw 2.8도  ->", yaw_to_quat(2.8), " (수업 z 0.0244, w 0.9997)")
    print("수업 11/27 origin    yaw 0도    ->", yaw_to_quat(0.0), "    (수업 z 0.0, w 1.0)")
    print("수업 12/01 green cube z 0.998, w 0.061 ->", quat_to_yaw(0.998, 0.061), "도 (수업 173.04도)")
    print("수업 12/01 origin     z 0.709, w 0.705 ->", quat_to_yaw(0.709, 0.705), "도 (수업 90.36도)")
    print("왼쪽(90도), 뒤(180도), 오른쪽(-90도) ->", yaw_to_quat(90), yaw_to_quat(180), yaw_to_quat(-90))
    print(position_entry("red box", 0.875, 2.658, 53.427), " <- 수업 11/27 tf2_echo 예")
