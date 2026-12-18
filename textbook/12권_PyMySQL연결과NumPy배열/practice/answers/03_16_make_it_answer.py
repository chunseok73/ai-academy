# 12권 · 3 실습 16 해답
import numpy as np

scores = np.array([[88, 92, 75, 60],
                   [95, 81, 67, 90],
                   [72, 58, 99, 85]])
print("shape:", scores.shape)
print("2번 학생:", scores[1])
print("세 번째 과목:", scores[:, 2])
print("5점씩 더한 점수:")
print(scores + 5)
print("1차원:", scores.reshape(-1))
