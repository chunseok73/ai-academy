# 12권 · 3 실습 13 일부러 만든 오류: 원소 12개를 5행 3열(15칸)로 바꿀 수 없습니다.
import numpy as np

a = np.arange(1, 13)
b = a.reshape(5, 3)
print(b)
