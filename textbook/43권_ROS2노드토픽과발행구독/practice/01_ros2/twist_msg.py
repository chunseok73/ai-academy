# 43권 · 10 실습 11 메시지는 파이썬에서 객체: Twist를 만들고, 형식이 다른 값을 넣어 보기
from geometry_msgs.msg import Twist
from std_msgs.msg import UInt16

m = Twist()                       # 만들면 모든 칸이 0.0
m.linear.x = 0.1                  # 앞으로 0.1 m/s
m.angular.z = 0.5                 # 왼쪽으로 0.5 rad/s 회전
print(m)
print("linear.x 의 자료형:", type(m.linear.x).__name__)

for label, action in [("Twist linear.x 에 정수 1", lambda: setattr(m.linear, "x", 1)),
                      ("UInt16 data 에 -1", lambda: UInt16(data=-1)),
                      ("UInt16 data 에 70000", lambda: UInt16(data=70000))]:
    try:
        action()
        print(label, "-> 들어감")
    except (AssertionError, TypeError, ValueError) as e:
        print(label, "-> 오류:", e)
