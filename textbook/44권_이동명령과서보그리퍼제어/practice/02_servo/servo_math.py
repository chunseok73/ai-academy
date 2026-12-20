# 44권 · 10 실습 29 서보 값과 각도, 자료형 검사
from study_servo_msgs.msg import ServoPosition

# 수업 로봇의 버스 서보는 0~1000 값을 씀. 이 교재는 흔히 쓰는 0~1000 = 0~240도로 가정 (로봇 설명서로 확인할 것)
DEG_PER_UNIT = 240 / 1000      # 값 1당 0.24도
CENTER = 500                   # 가운데 = 0도로 봄


def to_deg(value):
    return round((value - CENTER) * DEG_PER_UNIT, 1)


def to_value(deg):
    return round(CENTER + deg / DEG_PER_UNIT)


for v, note in [(0, "끝"), (200, "그리퍼 열기(수업)"), (400, "베이스 오른쪽(수업)"), (500, "가운데"),
                (600, "베이스 왼쪽, 그리퍼 닫기(수업)"), (1000, "끝")]:
    print(f"값 {v:4d} -> {to_deg(v):+6.1f}도   {note}")
print("90도는 값", to_value(90), "/ -45도는 값", to_value(-45))

for bad in (-100, 70000, 600.0):
    try:
        ServoPosition(id=1, position=bad)
        print(f"position={bad!r} -> 들어감")
    except (AssertionError, TypeError) as e:
        print(f"position={bad!r} -> 오류: {e}")
