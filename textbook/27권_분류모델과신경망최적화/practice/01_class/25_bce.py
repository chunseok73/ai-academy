# 27권 · 6 실습 25 binary_crossentropy: 확률이 정답과 얼마나 다른가
import numpy as np
from sklearn.metrics import log_loss


def bce(y, p):
    return -(y * np.log(p) + (1 - y) * np.log(1 - p))


print("정답 y = 1(좋아요)일 때")
for p in [0.99, 0.9, 0.6, 0.5, 0.1, 0.01]:
    print(f"  예측 확률 {p:4.2f}  손실 {bce(1, p):6.3f}   (MSE였다면 {(1 - p) ** 2:5.3f})")

y = np.array([1, 0, 1, 1])
p = np.array([0.9, 0.2, 0.6, 0.3])
print("네 개의 평균 손실(직접):", round(bce(y, p).mean(), 4))
print("scikit-learn log_loss :", round(log_loss(y, p), 4))
