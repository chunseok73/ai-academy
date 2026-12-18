# 28권 · 6 실습 37 Dropout은 무엇을 하나
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import numpy as np
import tensorflow as tf

tf.keras.utils.set_random_seed(42)
drop = tf.keras.layers.Dropout(0.3)
x = np.ones((1, 10), dtype="float32")               # 뉴런 10개의 출력이 모두 1이라고 할 때

print("(1) 학습할 때 1회:", drop(x, training=True).numpy().round(3))
print("(1) 학습할 때 2회:", drop(x, training=True).numpy().round(3))
print("(2) 예측할 때    :", drop(x, training=False).numpy())

many = drop(np.ones((1, 10000), dtype="float32"), training=True).numpy()
print(f"(3) 뉴런 10000개 중 꺼진 비율 {np.mean(many == 0):.3f}, 평균 {many.mean():.3f}")
