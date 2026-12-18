# 27권 · 6 실습 33 빈칸 완성: 분류 평가 지표 직접 계산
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
precision = tp / (tp + fn)            # 빈칸 1: "좋아요"라고 예측한 것 중 진짜 좋아요의 비율
recall = tp / (tp + tn)               # 빈칸 2: 진짜 좋아요 중 맞힌 비율

print(f"TP {tp}  FP {fp}  FN {fn}  TN {tn}")
print(f"정확도 {accuracy:.2f}  정밀도 {precision:.2f}  재현율 {recall:.2f}")
print("scikit-learn과 같음:",
      np.isclose(accuracy, accuracy_score(y_true, pred)),
      np.isclose(precision, precision_score(y_true, pred)),
      np.isclose(recall, recall_score(y_true, pred)))
