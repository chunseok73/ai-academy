# 12권 · 3 실습 11 자료형 dtype과 astype: 배열의 원소는 모두 같은 자료형입니다.
import numpy as np

a = np.array([1, 2, 3])
b = np.array([1.3, 2.5, 3.8])
c = np.array(["tiger", "lion", "rabbit"])
d = np.array([1, "2", 3])
for name, x in [("a", a), ("b", b), ("c", c), ("d", d)]:
    print(name, x, x.dtype)
print()
print("b.astype(int) :", b.astype(int))
print("a.astype(float):", a.astype(float))
print("bool로 바꾸기 :", np.array([-2, 0, 1, 7]).astype(bool))
