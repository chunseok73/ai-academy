# 25권 · 6 실습 5 영화 평점 예측(수업 tf02_regression을 PC에서)
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
from pathlib import Path
import numpy as np
import pandas as pd
import tensorflow as tf

tf.keras.utils.set_random_seed(42)
df = pd.read_csv(Path(__file__).parent.parent / "data" / "movies_dataset.csv")

# 1. 문자 → 숫자 (6-2에서 자세히)
genre_map = {g: i for i, g in enumerate(df["genre"].unique())}
age_map = {"10대": 1, "20대": 2, "30대": 3, "40대": 4, "50대이상": 5}
df["genre_num"] = df["genre"].map(genre_map)
df["age_num"] = df["user_age"].map(age_map)
df["gender_num"] = (df["user_gender"] == "M").astype(int)
year_min, year_max = df["year"].min(), df["year"].max()
df["year_norm"] = (df["year"] - year_min) / (year_max - year_min)

# 2. 입력 X와 정답 y
X = df[["genre_num", "age_num", "gender_num", "year_norm"]].values
y = df["rating"].values
print("X 모양:", X.shape, " y 모양:", y.shape)
print("첫 행 X:", X[0].round(3), " 정답 y:", y[0])

# 3. 모델, 4. 컴파일, 5. 학습
model = tf.keras.Sequential([tf.keras.Input(shape=(4,)), tf.keras.layers.Dense(1)])
model.compile(optimizer="adam", loss="mse", metrics=["mae"])
hist = model.fit(X, y, epochs=10, batch_size=64, verbose=0)
for e in [1, 5, 10]:
    print(f"epoch {e:2d}  loss {hist.history['loss'][e - 1]:.3f}  mae {hist.history['mae'][e - 1]:.3f}")

# 6. 예측: Action / 20대 / 남성 / 2020년
sample = np.array([[genre_map["Action"], 2, 1, (2020 - year_min) / (year_max - year_min)]])
pred = model.predict(sample, verbose=0)
print(f"Action / 20대 / 남성 / 2020년의 예측 평점: {pred[0][0]:.2f}")
print("전체 평점 평균:", round(y.mean(), 2))
