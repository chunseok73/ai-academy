# 25권 · 6 실습 2 뉴런 하나의 계산: 가중치(w)와 편향(b)
import numpy as np

x = np.array([0.9, 0.5, 0.7])        # 입력: 직주근접, 교통, 학군 점수(0~1)
w = np.array([4.0, 2.0, 3.0])        # 가중치: 입력마다 얼마나 중요한가
b = 1.0                              # 편향: 기준값

# (1) 하나씩 곱해서 더하기
total = 0
for xi, wi in zip(x, w):
    total += xi * wi
print("(1) w1*x1 + w2*x2 + w3*x3 + b =", round(total + b, 2))

# (2) numpy의 dot으로 한 번에
z = np.dot(x, w) + b
print("(2) np.dot(x, w) + b =", round(z, 2))

# (3) 활성화 함수 f를 거친 출력 y = f(z)
def relu(v):
    return np.maximum(0, v)

print("(3) relu(5.2) =", relu(5.2), " relu(-1.5) =", relu(-1.5))

# (4) 입력 세 묶음을 한 번에 (행 = 데이터 하나)
X = np.array([[0.9, 0.5, 0.7],
              [0.2, 0.9, 0.4],
              [0.1, 0.1, 0.1]])
print("(4) 세 집의 출력:", relu(X @ w + b))
