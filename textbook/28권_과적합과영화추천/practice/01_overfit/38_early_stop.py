# 28권 · 6 실습 38 EarlyStopping: 검증 손실이 나빠지면 멈추기
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import tensorflow as tf
from movie_prep import split_like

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

for name, dropout, callbacks in [
    ("(1) 100 epoch 끝까지", 0.0, []),
    ("(2) EarlyStopping", 0.0, [tf.keras.callbacks.EarlyStopping(
        monitor="val_loss", patience=10, restore_best_weights=True)]),
    ("(3) Dropout 0.3 + EarlyStopping", 0.3, [tf.keras.callbacks.EarlyStopping(
        monitor="val_loss", patience=10, restore_best_weights=True)]),
]:
    tf.keras.utils.set_random_seed(42)
    model = big_model(dropout)
    h = model.fit(X_small, y_small, epochs=100, batch_size=32, verbose=0,
                  validation_split=0.2, callbacks=callbacks).history
    loss, acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"{name:32s} 학습한 epoch {len(h['loss']):3d}  시험 loss {loss:.3f}  시험 정확도 {acc:.4f}")
