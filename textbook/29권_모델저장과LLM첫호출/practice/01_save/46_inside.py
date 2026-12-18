# 29권 · 6 실습 46 .keras 파일 안에는 무엇이 있나, 가중치만 저장하기
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import json
import zipfile
from pathlib import Path

import numpy as np
import tensorflow as tf

SAVE = Path(__file__).parent / "saved"

# (1) .keras 파일은 zip 묶음입니다
with zipfile.ZipFile(SAVE / "movie_model.keras") as z:
    for info in z.infolist():
        print(f"(1) {info.filename:<20} {info.file_size:7d} 바이트")
    config = json.loads(z.read("config.json"))
layers = config["config"]["layers"]
print("(1) config.json의 층:", [(l["class_name"], l["config"].get("units")) for l in layers])

# (2) 가중치만 저장 (.weights.h5): 구조와 컴파일 설정은 들어 있지 않음
model = tf.keras.models.load_model(SAVE / "movie_model.keras")
model.save_weights(SAVE / "movie.weights.h5")
print(f"(2) movie.weights.h5 {(SAVE / 'movie.weights.h5').stat().st_size / 1024:.1f} KB")


def build(hidden):
    return tf.keras.Sequential([
        tf.keras.Input(shape=(4,)),
        tf.keras.layers.Dense(hidden, activation="relu"),
        tf.keras.layers.Dropout(0.3),
        tf.keras.layers.Dense(32, activation="relu"),
        tf.keras.layers.Dense(1, activation="sigmoid"),
    ])


x = np.array([[0, 2, 1, 0.5], [3, 5, 0, 0.9]])          # 아무 입력 2개
same = build(64)                                          # 같은 구조를 코드로 다시 만들고
same.load_weights(SAVE / "movie.weights.h5")              # 가중치만 채움
print("(2) 같은 구조 + 가중치:", np.allclose(model.predict(x, verbose=0), same.predict(x, verbose=0)))

try:
    build(16).load_weights(SAVE / "movie.weights.h5")     # 구조가 다르면
except Exception as e:
    print("(3) 구조가 다르면:", type(e).__name__)
