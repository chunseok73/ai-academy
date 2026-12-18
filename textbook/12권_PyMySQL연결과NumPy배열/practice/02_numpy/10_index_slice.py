# 12권 · 3 실습 10 인덱싱과 슬라이싱: 위치 번호는 0부터, 슬라이스는 끝 번호를 포함하지 않습니다.
import numpy as np

a = np.array([1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
print(a[2], a[-1])
print(a[1:4])
print(a[:3], a[7:])
print(a[::2])

b = np.array([[1, 2, 3, 4],
              [5, 6, 7, 8]])
print(b[1, 2])
print(b[0, 1:3])
print(b[:, 2])
print(b[:, 1:3])
