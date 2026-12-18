# 27권 · 6 실습 24 sigmoid: 점수를 0~1 확률로
import numpy as np


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


z = np.array([-5, -2, -0.5, 0, 0.5, 2, 5])           # 뉴런이 계산한 점수 w·x + b
p = sigmoid(z)
for zi, pi in zip(z, p):
    label = "좋아요(1)" if pi >= 0.5 else "별로(0)"
    print(f"z = {zi:5.1f}  →  확률 {pi:.3f}  →  {label}")
print("확률이 0.5인 점수:", z[np.isclose(p, 0.5)])
