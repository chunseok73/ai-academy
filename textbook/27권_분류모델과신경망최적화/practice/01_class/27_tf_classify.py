# 27권 · 6 실습 27 좋아요 분류 모델(수업 tf03_classification)
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import numpy as np
import tensorflow as tf
from movie_prep import split_like

tf.keras.utils.set_random_seed(42)
X_train, X_test, y_train, y_test, prep, test_df = split_like()

model = tf.keras.Sequential([
    tf.keras.Input(shape=(4,)),
    tf.keras.layers.Dense(16, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid"),     # 이진 분류: 마지막은 sigmoid 1개
])
model.compile(optimizer=tf.keras.optimizers.Adam(0.01), loss="binary_crossentropy", metrics=["accuracy"])
hist = model.fit(X_train, y_train, epochs=10, batch_size=64, verbose=0, validation_split=0.2)
h = hist.history
for e in [1, 5, 10]:
    print(f"epoch {e:2d}  loss {h['loss'][e-1]:.4f}  acc {h['accuracy'][e-1]:.4f}"
          f"  val_loss {h['val_loss'][e-1]:.4f}  val_acc {h['val_accuracy'][e-1]:.4f}")

loss, acc = model.evaluate(X_test, y_test, verbose=0)
print(f"시험 데이터  loss {loss:.4f}  정확도 {acc:.4f}")

# 예측: Animation / 20대 / 여성 / 2021년 영화를 좋아할 확률(수업 예)
year = (2021 - prep["year_min"]) / (prep["year_max"] - prep["year_min"])
sample = np.array([[prep["genre_map"]["Animation"], 2, 0, year]])
prob = model.predict(sample, verbose=0)[0][0]
print(f"Animation / 20대 / 여성 / 2021년: 좋아할 확률 {prob * 100:.1f}% → {'좋아요' if prob >= 0.5 else '별로'}")
