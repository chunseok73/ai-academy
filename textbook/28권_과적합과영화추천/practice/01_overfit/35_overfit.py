# 28권 · 6 실습 35 과적합 만들어 보기: 작은 데이터 + 큰 모델 + 많은 epoch
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import matplotlib.pyplot as plt
import tensorflow as tf
from movie_prep import split_like

plt.rcParams["font.family"] = "Malgun Gothic"
tf.keras.utils.set_random_seed(42)
X_train, X_test, y_train, y_test, prep, train_df = split_like()
X_small, y_small = X_train[:300], y_train[:300]      # 일부러 학습 데이터를 300행으로 줄임
def big_model(dropout=0.0):
    layers = [tf.keras.Input(shape=(4,))]
    for n in [256, 128, 64]:                          # 일부러 큰 모델
        layers.append(tf.keras.layers.Dense(n, activation="relu"))
        if dropout:
            layers.append(tf.keras.layers.Dropout(dropout))
    layers.append(tf.keras.layers.Dense(1, activation="sigmoid"))
    model = tf.keras.Sequential(layers)
    model.compile(optimizer=tf.keras.optimizers.Adam(0.003), loss="binary_crossentropy", metrics=["accuracy"])
    return model

model = big_model()
print("파라미터 수:", model.count_params(), " 학습 행 수:", len(X_small))
h = model.fit(X_small, y_small, epochs=100, batch_size=32, verbose=0,
              validation_data=(X_test[:1000], y_test[:1000])).history   # 시험 데이터 일부를 검증용으로 봄
for e in [1, 10, 20, 40, 70, 100]:
    print(f"epoch {e:3d}  loss {h['loss'][e-1]:.3f}  val_loss {h['val_loss'][e-1]:.3f}"
          f"  acc {h['accuracy'][e-1]:.3f}  val_acc {h['val_accuracy'][e-1]:.3f}")
best = min(range(100), key=lambda i: h["val_loss"][i])
print(f"val_loss가 가장 낮은 epoch: {best + 1} ({h['val_loss'][best]:.3f})")

plt.figure(figsize=(6, 2.8))
plt.plot(h["loss"], label="loss (학습)")
plt.plot(h["val_loss"], label="val_loss (검증)")
plt.axvline(best, color="gray", ls=":")
plt.xlabel("epoch")
plt.ylabel("binary_crossentropy")
plt.title("작은 데이터에서 큰 모델의 학습 곡선")
plt.legend()
plt.show()
