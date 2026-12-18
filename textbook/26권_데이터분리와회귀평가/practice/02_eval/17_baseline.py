# 26권 · 6 실습 17 기준 모델: 모두에게 평균을 답하면
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from movie_prep import load, make_prep, to_X

df = load()
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
prep = make_prep(train_df)                       # 전처리 정보는 학습 데이터로만
X_train, y_train = to_X(train_df, prep), train_df["rating"].values
X_test, y_test = to_X(test_df, prep), test_df["rating"].values

base = y_train.mean()                            # 학습 데이터의 평균 평점
pred = np.full(len(y_test), base)                # 시험 데이터 모두에 같은 값으로 답함
print(f"기준 모델: 누구에게나 {base:.3f}점")
print(f"MAE  {mean_absolute_error(y_test, pred):.3f}")
print(f"MSE  {mean_squared_error(y_test, pred):.3f}")
print(f"RMSE {np.sqrt(mean_squared_error(y_test, pred)):.3f}")
print(f"R²   {r2_score(y_test, pred):.4f}")
