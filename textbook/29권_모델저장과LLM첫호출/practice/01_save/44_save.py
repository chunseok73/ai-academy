# 29권 · 6 실습 44 학습한 모델과 전처리 정보를 파일로 저장(수업 tf07 1~5)
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import json
from pathlib import Path

import tensorflow as tf
from movie_prep import FEATURES, split_like

SAVE = Path(__file__).parent / "saved"            # 저장할 폴더 (실습 폴더 안)
SAVE.mkdir(exist_ok=True)
MODEL_PATH = SAVE / "movie_model.keras"           # 모델 파일 (Keras 3 표준 형식)
PREP_PATH = SAVE / "preprocess.json"              # 전처리 정보 파일

# 1. 데이터 준비와 2. 모델 학습 (28권 6 실습 40과 같은 구조)
tf.keras.utils.set_random_seed(42)
X_train, X_test, y_train, y_test, prep, train_df = split_like()
model = tf.keras.Sequential([
    tf.keras.Input(shape=(4,)),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid"),
])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
model.fit(X_train, y_train, epochs=20, batch_size=64, verbose=0)

# 3. 모델 저장 (.keras = 구조 + 가중치 + 컴파일 설정)
model.save(MODEL_PATH)

# 4. 전처리 정보 저장 (.keras 파일에는 들어가지 않음)
prep["features"] = FEATURES
with open(PREP_PATH, "w", encoding="utf-8") as f:
    json.dump(prep, f, ensure_ascii=False, indent=2)

# 5. 확인용 기록: 저장 전 모델의 시험 정확도와 앞 5개 예측
_, acc = model.evaluate(X_test, y_test, verbose=0)
pred = model.predict(X_test[:5], verbose=0).ravel()
with open(SAVE / "before.json", "w", encoding="utf-8") as f:
    json.dump({"acc": float(acc), "pred": [float(p) for p in pred]}, f)

print("=== 저장 완료 ===")
for p in [MODEL_PATH, PREP_PATH]:
    print(f"{p.name:<20} {p.stat().st_size / 1024:6.1f} KB")
print(f"저장 전 시험 정확도 {acc:.4f}")
print("저장 전 예측(앞 5개)", pred.round(4))
