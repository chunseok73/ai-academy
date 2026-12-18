# 25권 · 6 실습 1 규칙을 사람이 쓰기와 데이터로 찾기
import numpy as np

# (1) 기존 프로그램: 사람이 규칙(알고리즘)을 직접 씁니다
def price_rule(area):                     # 넓이(평) → 집값(천만 원)
    return 3 * area + 10

print("(1) 사람이 쓴 규칙으로 계산:", [price_rule(a) for a in [20, 30, 40]])

# (2) 인공지능: 입력(넓이)과 정답(실제 집값)을 주고 규칙을 찾게 합니다
area = np.array([18, 22, 25, 30, 34, 40])           # 입력 X
price = np.array([66, 77, 84, 101, 112, 129])       # 정답 y
w, b = np.polyfit(area, price, 1)                   # y = w*x + b 의 w, b를 데이터로 찾기
print(f"(2) 데이터로 찾은 규칙: 집값 = {w:.2f} * 넓이 + {b:.2f}")

# (3) 찾은 규칙으로 처음 보는 넓이를 예측합니다
for a in [20, 30, 45]:
    print(f"(3) 넓이 {a}평 예측: {w * a + b:.1f}")
