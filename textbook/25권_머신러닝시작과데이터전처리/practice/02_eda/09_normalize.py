# 25권 · 6 실습 9 정규화 전과 후의 학습 비교
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
from pathlib import Path
import numpy as np
import pandas as pd
import tensorflow as tf

df = pd.read_csv(Path(__file__).parent.parent / "data" / "movies_dataset.csv")
df["genre_num"] = df["genre"].map({g: i for i, g in enumerate(df["genre"].unique())})
df["age_num"] = df["user_age"].map({"10대": 1, "20대": 2, "30대": 3, "40대": 4, "50대이상": 5})
df["gender_num"] = (df["user_gender"] == "M").astype(int)

# (1) Min-Max 정규화: (값 - 최솟값) / (최댓값 - 최솟값) → 0~1
df["year_norm"] = (df["year"] - df["year"].min()) / (df["year"].max() - df["year"].min())
print(df[["genre_num", "age_num", "gender_num", "year", "year_norm"]].agg(["min", "max"]).round(3).to_string())

# (2) year를 그대로 넣을 때와 정규화해서 넣을 때 학습 비교
def train(cols):
    tf.keras.utils.set_random_seed(42)
    X = df[cols].values.astype("float32")
    model = tf.keras.Sequential([tf.keras.Input(shape=(4,)), tf.keras.layers.Dense(1)])
    model.compile(optimizer="adam", loss="mse")
    return model.fit(X, df["rating"].values, epochs=10, batch_size=64, verbose=0).history["loss"]

for name, col in [("year 그대로 ", "year"), ("year 정규화", "year_norm")]:
    loss = train(["genre_num", "age_num", "gender_num", col])
    print(f"(2) {name}  epoch 1: {loss[0]:12.3f}   epoch 10: {loss[9]:8.3f}")
