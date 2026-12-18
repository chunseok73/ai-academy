# 28권 · 6 실습 36 모델 A·B·C 비교(수업 tf04_improve)
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import tensorflow as tf
from movie_prep import split_like

X_train, X_test, y_train, y_test, prep, train_df = split_like()
D = tf.keras.layers.Dense
models = {                                      # 층은 난수를 고정한 뒤에 만들도록 함수(lambda)로 둠
    "A 단순(16)": lambda: [D(16, activation="relu")],
    "B 레이어+(64, 32)": lambda: [D(64, activation="relu"), D(32, activation="relu")],
    "C Dropout(64, 32)": lambda: [D(64, activation="relu"), tf.keras.layers.Dropout(0.3),
                                  D(32, activation="relu"), tf.keras.layers.Dropout(0.3)],
}
for name, make_hidden in models.items():
    tf.keras.utils.set_random_seed(42)
    model = tf.keras.Sequential([tf.keras.Input(shape=(4,))] + make_hidden() + [D(1, activation="sigmoid")])
    model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
    h = model.fit(X_train, y_train, epochs=10, batch_size=64, verbose=0).history
    _, acc = model.evaluate(X_test, y_test, verbose=0)
    print(f"모델 {name:18s} 파라미터 {model.count_params():5d}  학습 정확도 {h['accuracy'][-1]:.4f}  시험 정확도 {acc:.4f}")
