# 12권 · 3 실습 9 배열 만들기: 리스트와 NumPy 배열은 *, +가 다르게 동작합니다.
import numpy as np

print("NumPy 버전:", np.__version__)
prices = [3000, 1500, 2000]
arr = np.array(prices)
print("리스트 * 2 :", prices * 2)
print("배열 * 2   :", arr * 2)
print("배열 + 100 :", arr + 100)
print("type:", type(arr).__name__, "/ dtype:", arr.dtype)
print()

a = np.array(10)                                     # 0차원
b = np.array([1, 2, 3, 4])                           # 1차원
c = np.array([[1, 2], [3, 4]])                       # 2차원
d = np.array([[[1, 2], [3, 4]], [[5, 6], [7, 8]]])   # 3차원
for name, x in [("a", a), ("b", b), ("c", c), ("d", d)]:
    print(name, "ndim =", x.ndim, "/ shape =", x.shape)
