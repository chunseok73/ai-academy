# 27권 · 6 실습 32 최적화 방법과 학습률 비교
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import matplotlib.pyplot as plt
import tensorflow as tf
from movie_prep import split_like

plt.rcParams["font.family"] = "Malgun Gothic"
X_train, X_test, y_train, y_test, prep, test_df = split_like()

settings = [
    ("SGD 0.01", lambda: tf.keras.optimizers.SGD(0.01)),
    ("Adam 0.001", lambda: tf.keras.optimizers.Adam(0.001)),
    ("Adam 0.01", lambda: tf.keras.optimizers.Adam(0.01)),
]
plt.figure(figsize=(6, 2.8))
for name, make_opt in settings:
    tf.keras.utils.set_random_seed(42)
    model = tf.keras.Sequential([tf.keras.Input(shape=(4,)), tf.keras.layers.Dense(16, activation="relu"),
                                 tf.keras.layers.Dense(1, activation="sigmoid")])
    model.compile(optimizer=make_opt(), loss="binary_crossentropy", metrics=["accuracy"])
    loss = model.fit(X_train, y_train, epochs=8, batch_size=128, verbose=0).history["loss"]
    _, acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"{name:10s}  epoch 1 loss {loss[0]:.4f}  epoch 8 loss {loss[-1]:.4f}  시험 정확도 {acc:.4f}")
    plt.plot(range(1, 9), loss, marker="o", label=name)
plt.xlabel("epoch")
plt.ylabel("학습 loss")
plt.title("최적화 방법별 학습 곡선")
plt.legend()
plt.show()
