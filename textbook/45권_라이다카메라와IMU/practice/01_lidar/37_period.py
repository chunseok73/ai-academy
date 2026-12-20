# 45권 · 10 실습 37 라이다의 주기: 10 Hz, 0.1초, 그리고 처리가 주기보다 느리면
from ros_lib import show

show([
    "python3 period.py measure",
    "python3 period.py slow 10",
    "python3 period.py slow 1",
], bg=["python3 fake_lidar.py"])
