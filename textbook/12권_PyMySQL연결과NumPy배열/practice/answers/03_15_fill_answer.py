# 12권 · 3 실습 15 해답
import numpy as np

sales = np.array([120, 135, 150, 160, 158, 170, 180, 175, 165, 150, 140, 190])

quarters = sales.reshape(4, 3)
print("분기별 표:")
print(quarters)
print("2분기(4~6월):", quarters[1])
print("분기별 마지막 달:", quarters[:, -1])
