# 27권 · 6 실습 26 분류의 기준 모델: 많은 쪽으로만 답하기
import numpy as np
from sklearn.metrics import accuracy_score
from movie_prep import split_like

X_train, X_test, y_train, y_test, prep, test_df = split_like()
print("학습 데이터 like 비율:", round(y_train.mean(), 4), " 시험:", round(y_test.mean(), 4))

most = int(y_train.mean() >= 0.5)                     # 학습 데이터에서 더 많은 쪽
pred = np.full(len(y_test), most)
print(f"기준 모델: 누구에게나 {most}로 답함")
print(f"정확도(accuracy) {accuracy_score(y_test, pred):.4f}")
print(f"동전 던지기(무작위)의 기대 정확도 0.5")
