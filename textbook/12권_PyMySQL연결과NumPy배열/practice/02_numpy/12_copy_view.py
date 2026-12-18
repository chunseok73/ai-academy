# 12권 · 3 실습 12 copy와 view: 복사본은 따로, view와 슬라이스는 원본을 함께 씁니다.
import numpy as np

a = np.array([1, 2, 3, 4, 5])
c = a.copy()
v = a.view()
a[0] = 10
print("a    :", a)
print("copy :", c)
print("view :", v)
print("copy의 base는 None:", c.base is None, "/ view의 base는 a:", v.base is a)
print()

part = a[1:3]
part[0] = 99
print("슬라이스 part:", part)
print("part를 바꾼 뒤 a:", a)
