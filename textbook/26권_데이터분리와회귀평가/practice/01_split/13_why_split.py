# 26권 · 6 실습 13 외워서 맞히기와 처음 보는 문제
import numpy as np

rng = np.random.default_rng(0)
x = np.arange(12, dtype=float)
y = 2 * x + 1 + rng.normal(0, 2, 12)             # 규칙 y = 2x + 1 에 잡음을 더한 자료
test_idx = [2, 5, 8, 11]                          # 이 4개는 학습에 쓰지 않고 시험용으로 둡니다
train_idx = [i for i in range(12) if i not in test_idx]

def mae(a, b):
    return np.mean(np.abs(a - b))

for deg in [1, 7]:                               # 1차식(직선)과 7차식(구불구불한 곡선)
    coef = np.polyfit(x[train_idx], y[train_idx], deg)
    pred = np.polyval(coef, x)
    print(f"{deg}차식  학습 데이터 오차 {mae(pred[train_idx], y[train_idx]):7.3f}"
          f"   시험 데이터 오차 {mae(pred[test_idx], y[test_idx]):9.3f}")
