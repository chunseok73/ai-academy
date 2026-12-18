# 26권 · 6 실습 14 train_test_split 기본
import numpy as np
from sklearn.model_selection import train_test_split

X = np.arange(10).reshape(-1, 1) * 10            # 입력 0, 10, ..., 90 (10행 1열)
y = np.arange(10)                                # 정답 0~9 (행 번호와 같게)

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print("(1) 모양:", X_train.shape, X_test.shape, y_train.shape, y_test.shape)
print("(1) 학습 정답:", y_train, " 시험 정답:", y_test)
print("(1) X와 y가 같은 행끼리 붙어 있나:", (X_test.ravel() == y_test * 10).all())

_, _, _, y_test2 = train_test_split(X, y, test_size=0.2, random_state=42)
print("(2) 같은 random_state로 다시:", y_test2)
_, _, _, y_test3 = train_test_split(X, y, test_size=0.2, random_state=0)
print("(3) random_state=0:", y_test3)
_, _, _, y_test4 = train_test_split(X, y, test_size=0.2, shuffle=False)
print("(4) shuffle=False:", y_test4)
_, _, _, y_test5 = train_test_split(X, y, test_size=0.3, random_state=42)
print("(5) test_size=0.3:", y_test5)
