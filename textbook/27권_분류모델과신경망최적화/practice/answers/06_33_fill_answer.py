# 27권 · 6 실습 33 해답: 분류 평가 지표 직접 계산
import numpy as np
from sklearn.metrics import accuracy_score, precision_score, recall_score

y_true = np.array([1, 1, 1, 1, 0, 0, 0, 0, 1, 0])
prob = np.array([0.9, 0.7, 0.4, 0.6, 0.2, 0.55, 0.1, 0.65, 0.8, 0.45])
pred = (prob >= 0.5).astype(int)

tp = np.sum((pred == 1) & (y_true == 1))
fp = np.sum((pred == 1) & (y_true == 0))
fn = np.sum((pred == 0) & (y_true == 1))
tn = np.sum((pred == 0) & (y_true == 0))

accuracy = (tp + tn) / len(y_true)
precision = tp / (tp + fp)            # 빈칸 1: 예측 1 중 정답 1
recall = tp / (tp + fn)               # 빈칸 2: 정답 1 중 예측 1

print(f"TP {tp}  FP {fp}  FN {fn}  TN {tn}")
print(f"정확도 {accuracy:.2f}  정밀도 {precision:.2f}  재현율 {recall:.2f}")
print("scikit-learn과 같음:",
      np.isclose(accuracy, accuracy_score(y_true, pred)),
      np.isclose(precision, precision_score(y_true, pred)),
      np.isclose(recall, recall_score(y_true, pred)))
