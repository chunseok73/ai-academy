# 15권 · 3 실습 43 한 창에 그래프 여러 개(subplot)
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = "Malgun Gothic"   # 한글 글꼴(Windows의 맑은 고딕)
plt.rcParams["axes.unicode_minus"] = False       # 음수 기호가 네모로 보이는 것 막기

yp1 = np.array([2, 8, 1, 9, 5, 7])
yp2 = np.array([1, 9, 2, 8, 3, 4])

plt.figure(figsize=(7, 3))
plt.subplot(1, 2, 1)          # 1행 2열 중 1번째 칸
plt.plot(yp1)
plt.title("왼쪽")

plt.subplot(1, 2, 2)          # 1행 2열 중 2번째 칸
plt.plot(yp2, color="orange")
plt.title("오른쪽")

plt.suptitle("전체 제목")
print("칸 개수:", len(plt.gcf().axes))
plt.show()
