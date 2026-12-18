# 26권 · 6 실습 18 TensorFlow 회귀 모델을 시험 데이터로 평가
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import tensorflow as tf
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from movie_prep import load, make_prep, to_X

tf.keras.utils.set_random_seed(42)
df = load()
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
prep = make_prep(train_df)                       # 전처리 정보는 학습 데이터로만
X_train, y_train = to_X(train_df, prep), train_df["rating"].values
X_test, y_test = to_X(test_df, prep), test_df["rating"].values

for lr in [0.001, 0.01]:                         # adam의 기본 학습률 0.001, 그리고 10배
    tf.keras.utils.set_random_seed(42)
    model = tf.keras.Sequential([tf.keras.Input(shape=(4,)), tf.keras.layers.Dense(1)])
    model.compile(optimizer=tf.keras.optimizers.Adam(lr), loss="mse", metrics=["mae"])
    hist = model.fit(X_train, y_train, epochs=10, batch_size=64, verbose=0)
    loss, mae = model.evaluate(X_test, y_test, verbose=0)  # 학습에 쓰지 않은 데이터로 채점
    pred = model.predict(X_test, verbose=0).ravel()
    print(f"학습률 {lr}")
    print(f"  학습 데이터 마지막 epoch  loss {hist.history['loss'][-1]:.3f}  mae {hist.history['mae'][-1]:.3f}")
    print(f"  시험 데이터 evaluate      loss {loss:.3f}  mae {mae:.3f}  R² {r2_score(y_test, pred):.4f}")
    print(f"  예측값 범위 {pred.min():.2f} ~ {pred.max():.2f}")
