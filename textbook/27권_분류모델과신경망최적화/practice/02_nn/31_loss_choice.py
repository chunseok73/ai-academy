# 27권 · 6 실습 31 문제에 맞는 마지막 층과 손실함수
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import numpy as np
import tensorflow as tf

y_true = np.array([[1.0], [0.0], [1.0]])
y_prob = np.array([[0.8], [0.3], [0.4]])

bce = tf.keras.losses.BinaryCrossentropy()
mse = tf.keras.losses.MeanSquaredError()
mae = tf.keras.losses.MeanAbsoluteError()
print("분류 예측(확률)에 대한 손실")
print(f"  binary_crossentropy {float(bce(y_true, y_prob)):.4f}")
print(f"  mse                 {float(mse(y_true, y_prob)):.4f}")

r_true = np.array([[4.0], [2.5], [5.0]])
r_pred = np.array([[3.8], [3.5], [4.0]])
print("회귀 예측(평점)에 대한 손실")
print(f"  mse {float(mse(r_true, r_pred)):.4f}   mae {float(mae(r_true, r_pred)):.4f}")

# 다중 분류(장르 3가지 중 하나): softmax + sparse_categorical_crossentropy
logits = np.array([[2.0, 1.0, 0.1]])
prob = tf.nn.softmax(logits).numpy()
print("다중 분류 softmax 확률:", prob.round(3), " 합:", prob.sum().round(3))
scce = tf.keras.losses.SparseCategoricalCrossentropy()
print(f"  정답이 0번일 때 손실 {float(scce(np.array([0]), prob)):.4f}, 2번일 때 {float(scce(np.array([2]), prob)):.4f}")
