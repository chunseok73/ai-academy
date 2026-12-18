# 26권 · 6 실습 22 해답: 회귀 평가 지표를 직접 계산하기
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

y_true = np.array([4.0, 3.5, 5.0, 2.0, 4.5])     # 정답 평점
y_pred = np.array([3.8, 3.9, 4.1, 3.0, 4.4])     # 모델의 예측

err = y_pred - y_true
mae = np.mean(np.abs(err))                       # 빈칸 1: 절댓값의 평균
mse = np.mean(err ** 2)
rmse = np.sqrt(mse)                              # 빈칸 2: 제곱근
r2 = 1 - np.sum(err ** 2) / np.sum((y_true - y_true.mean()) ** 2)

print(f"MAE {mae:.3f}  MSE {mse:.3f}  RMSE {rmse:.3f}  R² {r2:.3f}")
print("scikit-learn과 같음:",
      np.isclose(mae, mean_absolute_error(y_true, y_pred)),
      np.isclose(mse, mean_squared_error(y_true, y_pred)),
      np.isclose(rmse, np.sqrt(mean_squared_error(y_true, y_pred))),
      np.isclose(r2, r2_score(y_true, y_pred)))
