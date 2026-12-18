# 25권 · 6 실습 4 학습(fit): 입력과 정답으로 w, b 찾기
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import numpy as np
import tensorflow as tf

tf.keras.utils.set_random_seed(42)
X = np.arange(10, dtype="float32").reshape(-1, 1)    # 입력 0~9 (10행 1열)
y = 2 * X + 1                                        # 정답: 숨겨 둔 규칙 y = 2x + 1

model = tf.keras.Sequential([tf.keras.Input(shape=(1,)), tf.keras.layers.Dense(1)])
model.compile(optimizer=tf.keras.optimizers.Adam(0.1), loss="mse")
hist = model.fit(X, y, epochs=200, verbose=0)        # 같은 데이터로 200번 반복 학습

loss = hist.history["loss"]
for e in [1, 10, 50, 100, 200]:
    print(f"epoch {e:3d}  loss {loss[e - 1]:.4f}")

w, b = model.get_weights()
print(f"찾은 규칙: y = {w[0][0]:.3f} * x + {b[0]:.3f}")
print("x = 10 예측:", model.predict(np.array([[10.0]]), verbose=0)[0][0].round(2))
