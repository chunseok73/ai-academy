# 12권 · 3 실습 13 형태 바꾸기와 반복: reshape는 원소 개수가 같을 때만 됩니다.
import numpy as np

a = np.arange(1, 13)         # 1부터 12까지 (13은 포함하지 않음)
print(a, a.shape)
b = a.reshape(4, 3)
print(b)
print("b.shape:", b.shape)
print("2×3×2 :", a.reshape(2, 3, 2).shape)
print("3×-1  :", a.reshape(3, -1).shape)
print("다시 1차원:", b.reshape(-1))
print()

for i, x in np.ndenumerate(b[:2]):
    print(i, x)
