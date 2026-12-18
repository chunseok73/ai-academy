# 26권 · 6 실습 20 scikit-learn 선형 회귀와 비교
import time
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from movie_prep import FEATURES, load, make_prep, to_X

df = load()
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
prep = make_prep(train_df)                       # 전처리 정보는 학습 데이터로만
X_train, y_train = to_X(train_df, prep), train_df["rating"].values
X_test, y_test = to_X(test_df, prep), test_df["rating"].values

start = time.perf_counter()
lr = LinearRegression()
lr.fit(X_train, y_train)                         # epoch 없이 식을 한 번에 풀어 w, b를 구함
took = time.perf_counter() - start

for name, w in zip(FEATURES, lr.coef_):
    print(f"w  {name:10s} {w:8.4f}")
print(f"b  (intercept_) {lr.intercept_:8.4f}")
pred = lr.predict(X_test)
print(f"시험 데이터 MAE {mean_absolute_error(y_test, pred):.3f}  R² {r2_score(y_test, pred):.4f}")
print("학습 시간 1초 미만:", took < 1)
