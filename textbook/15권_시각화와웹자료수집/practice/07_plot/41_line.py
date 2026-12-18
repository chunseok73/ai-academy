# 15권 · 3 실습 41 선 그래프: 값은 그대로 두고 모양만 바꿔 그립니다.
import matplotlib.pyplot as plt
import numpy as np

yp = np.array([2, 8, 1, 9, 5, 7])
yp2 = np.array([4, 8, 2, 7, 6, 4])

plt.figure(figsize=(6, 3))
plt.plot(yp)                          # (1) 기본: 실선, x는 0, 1, 2, ...
plt.plot(yp2, "o--r")                 # (2) 형식 문자열: 마커 o, 대시선 --, 빨강 r
plt.plot(yp + 3, marker="D", ls=":", color="#2a9d8f", ms=8, mfc="y")  # (3) 이름으로 지정

print("x 값:", list(range(len(yp))))
print("그린 선 개수:", len(plt.gca().lines))
plt.show()
