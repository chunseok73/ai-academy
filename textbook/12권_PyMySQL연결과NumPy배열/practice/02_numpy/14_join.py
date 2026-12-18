# 12권 · 3 실습 14 배열 합치기: 이어 붙이기(1차원)와 쌓기(2차원)
import numpy as np

a = np.array([1, 2])
b = np.array([3, 4])
for name, x in [("concatenate", np.concatenate((a, b))),
                ("hstack     ", np.hstack((a, b))),
                ("stack      ", np.stack((a, b))),
                ("vstack     ", np.vstack((a, b)))]:
    print(name, "shape", x.shape)
    print(x)
