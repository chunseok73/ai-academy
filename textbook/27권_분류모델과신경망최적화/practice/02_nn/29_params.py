# 27권 · 6 실습 29 층과 파라미터 수(수업 tf04 모델B)
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import tensorflow as tf

model = tf.keras.Sequential([
    tf.keras.Input(shape=(4,)),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid"),
], name="deeper")

n_in = 4
for layer in model.layers:
    w, b = layer.get_weights()
    print(f"{layer.name:8s} 출력 {layer.units:2d}개  w {str(w.shape):8s} b {str(b.shape):5s}"
          f"  파라미터 {n_in} × {layer.units} + {layer.units} = {layer.count_params():5d}")
    n_in = layer.units
print("모두:", model.count_params())
