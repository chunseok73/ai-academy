# 27권 · 6 실습 30 왜 층과 ReLU가 필요한가: XOR
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import numpy as np
import tensorflow as tf

X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype="float32")
y = np.array([0, 1, 1, 0])                    # 두 입력이 다르면 1 (XOR)


def train(make_hidden):
    tf.keras.utils.set_random_seed(42)                # 난수를 고정한 뒤에 층을 만듦
    model = tf.keras.Sequential([tf.keras.Input(shape=(2,))] + make_hidden()
                                + [tf.keras.layers.Dense(1, activation="sigmoid")])
    model.compile(optimizer=tf.keras.optimizers.Adam(0.05), loss="binary_crossentropy", metrics=["accuracy"])
    model.fit(np.tile(X, (100, 1)), np.tile(y, 100), epochs=3, batch_size=4, verbose=0)  # 네 점을 100번 반복해 300번 고침
    p = model.predict(X, verbose=0).ravel()
    return p.round(3), (p >= 0.5).astype(int)


cases = [
    ("(1) 숨겨진 층 없음", lambda: []),
    ("(2) Dense(8) 활성화 없음", lambda: [tf.keras.layers.Dense(8)]),
    ("(3) Dense(8, relu)", lambda: [tf.keras.layers.Dense(8, activation="relu")]),
]
for name, make_hidden in cases:
    prob, pred = train(make_hidden)
    print(f"{name:20s} 확률 {prob}  예측 {pred}  정답 {y}  맞힘 {(pred == y).sum()}/4")
