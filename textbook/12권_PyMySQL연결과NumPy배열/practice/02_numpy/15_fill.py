# 12권 · 3 실습 15 빈칸 완성: 1~12월 판매량을 분기별 표로 바꿔 봅니다.
import numpy as np

sales = np.array([120, 135, 150, 160, 158, 170, 180, 175, 165, 150, 140, 190])

quarters = None                    # 빈칸 1: sales를 4행 3열(분기 × 월)로
print("분기별 표:")
print(quarters)
print("2분기(4~6월):", None)        # 빈칸 2: quarters의 두 번째 행
print("분기별 마지막 달:", None)     # 빈칸 3: quarters의 모든 행, 마지막 열
