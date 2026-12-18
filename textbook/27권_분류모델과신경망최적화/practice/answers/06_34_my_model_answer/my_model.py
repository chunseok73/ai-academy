# 27권 · 6 실습 34 해답 예: 숨겨진 층 목록으로 분류 모델 만들기
import tensorflow as tf


def make_model(hidden):
    layers = [tf.keras.Input(shape=(4,))]
    for n in hidden:
        layers.append(tf.keras.layers.Dense(n, activation="relu"))
    layers.append(tf.keras.layers.Dense(1, activation="sigmoid"))
    model = tf.keras.Sequential(layers)
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    return model
