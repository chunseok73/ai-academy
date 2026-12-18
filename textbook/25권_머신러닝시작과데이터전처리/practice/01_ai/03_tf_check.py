# 25권 · 6 실습 3 TensorFlow 확인과 학습 전의 모델
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import numpy as np
import tensorflow as tf

print("TensorFlow 버전:", tf.__version__)
tf.keras.utils.set_random_seed(42)       # 처음 가중치를 정하는 난수를 고정

model = tf.keras.Sequential([
    tf.keras.Input(shape=(1,)),          # 입력 1개
    tf.keras.layers.Dense(1),            # 뉴런 1개: y = w*x + b
])
w, b = model.get_weights()
print("학습 전 w:", w.ravel().round(4), " b:", b.round(4))
print("파라미터 수:", model.count_params())

x = np.array([[1.0], [2.0], [3.0]])
print("학습 전 예측:", model.predict(x, verbose=0).ravel().round(3))
