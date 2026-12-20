# 47권 · 10 실습 60 빈칸 채우기: 보드 계산 함수
# 밑줄 빈칸 다섯 곳을 채웁니다. 확인: py 60_fill_check.py  (ROS 없이 Windows의 파이썬으로도 됨)


def mv_to_v(mv):
    """mV -> V (수업: data 8431 -> 8.431 V)"""
    return mv / ____                                                   # (1)


def percent(v, empty=6.4, full=8.4):
    """대략의 남은 양(%): empty V에서 0, full V에서 100, 그 밖은 0이나 100으로"""
    p = (v - empty) / (full - empty) * 100
    return round(min(max(p, 0), ____))                                  # (2)


def color_for(v):
    """전압에 맞는 표시 색: 7.6 V 이상 초록, 그 아래 7.0 V 이상 노랑, 더 낮으면 빨강"""
    if v >= 7.6:
        return (0, 255, 0)
    if v >= ____:                                                       # (3)
        return (255, 255, 0)
    return (255, 0, 0)


def beep_total(on_time, off_time, repeat):
    """부저 명령 하나가 끝날 때까지의 시간(초)"""
    return round((on_time + off_time) * ____, 3)                        # (4)


def rgb_cmd(r, g, b):
    """RGB 두 개를 같은 색으로 바꾸는 명령 한 줄 (수업 11/24 모양)"""
    one = f"red: {r}, green: {g}, blue: {b}"
    return ("ros2 topic pub --once /study_board/set_rgb study_board_msgs/msg/RGBStates "
            f'"{{states: [{{index: 1, {one}}}, {{____: 2, {one}}}]}}"')   # (5)
