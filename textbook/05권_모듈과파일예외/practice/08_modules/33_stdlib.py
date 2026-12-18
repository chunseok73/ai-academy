# 05권 · 1 실습 33 표준 모듈: Python에 들어 있는 기능을 import해서 씁니다.
import math
import random
from datetime import date

print(math.sqrt(16), math.ceil(28500 / 1000), math.pi)

random.seed(1)
print(random.randint(1, 6), random.randint(1, 6), random.randint(1, 6))
print(random.choice(["볼펜", "노트", "지우개"]))

d = date(2026, 12, 18)
print(d, d.weekday())
print((date(2026, 12, 31) - d).days, "일 남음")
