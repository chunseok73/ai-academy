# 29권 · 6 실습 45 새 프로그램에서 불러와 같은 결과인지 확인(수업 tf07 6~8)
# 6 실습 44를 먼저 실행해 saved 폴더를 만듭니다. 이 파일은 학습을 하지 않습니다.
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import json
from pathlib import Path

import numpy as np
import tensorflow as tf
from movie_prep import load, to_X
from sklearn.model_selection import train_test_split

SAVE = Path(__file__).parent / "saved"

# 7. 모델과 전처리 정보 불러오기
model = tf.keras.models.load_model(SAVE / "movie_model.keras")
with open(SAVE / "preprocess.json", encoding="utf-8") as f:
    prep = json.load(f)
print("전처리 정보의 키:", list(prep))
print("genre_map 앞 3개:", dict(list(prep["genre_map"].items())[:3]))

print("=== 불러온 모델 구조 ===")
for layer in model.layers:
    print(f"{layer.name:<10} {type(layer).__name__:<8} 파라미터 {layer.count_params():5d}")
print("전체 파라미터:", model.count_params())
print("컴파일 설정:", model.get_compile_config()["optimizer"]["class_name"],
      model.get_compile_config()["loss"])

# 8. 시험 데이터를 "불러온 전처리 정보"로 다시 만들어 비교
df = load()
_, test_df = train_test_split(df, test_size=0.2, random_state=42, stratify=df["like"])
X_test, y_test = to_X(test_df, prep), test_df["like"].values
with open(SAVE / "before.json", encoding="utf-8") as f:
    before = json.load(f)
pred = model.predict(X_test[:5], verbose=0).ravel()
_, acc = model.evaluate(X_test, y_test, verbose=0)
print("=== 저장 전 vs 불러온 뒤 ===")
print("저장 전 예측  :", np.round(before["pred"], 4))
print("불러온 뒤 예측:", pred.round(4))
print("예측값 일치   :", np.allclose(before["pred"], pred))
print(f"시험 정확도   : {before['acc']:.4f} -> {acc:.4f}")
