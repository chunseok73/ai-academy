# 28권 · 6 실습 40 내 취향으로 영화 추천받기(수업 tf05_recommend)
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import tensorflow as tf
from movie_prep import load, split_like, to_X

tf.keras.utils.set_random_seed(42)
X_train, X_test, y_train, y_test, prep, train_df = split_like()

# 1. 모델 학습 (수업 tf05와 같은 구조, epochs=20)
model = tf.keras.Sequential([
    tf.keras.Input(shape=(4,)),
    tf.keras.layers.Dense(64, activation="relu"),
    tf.keras.layers.Dropout(0.3),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid"),
])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
model.fit(X_train, y_train, epochs=20, batch_size=64, verbose=0)
print(f"시험 정확도 {model.evaluate(X_test, y_test, verbose=0)[1]:.4f}")

# 2. 영화 목록(영화마다 한 행)
movies = load()[["movie_id", "title", "genre", "year"]].drop_duplicates().copy()
print("영화 수:", len(movies))


def recommend(age, gender, k=10):
    m = movies.copy()
    m["user_age"], m["user_gender"] = age, gender     # 모든 영화에 내 정보를 붙임
    m["like_prob"] = model.predict(to_X(m, prep), verbose=0).ravel()
    return m.sort_values("like_prob", ascending=False).head(k)


# 3. 나의 취향 입력
MY_AGE = "20대"      # 10대 / 20대 / 30대 / 40대 / 50대이상
MY_GENDER = "M"      # M / F
top = recommend(MY_AGE, MY_GENDER)
label = "남성" if MY_GENDER == "M" else "여성"
print(f"=== {MY_AGE} {label}을 위한 영화 추천 TOP 10 ===")
for i, (_, row) in enumerate(top.iterrows(), 1):
    bar = "#" * int(row["like_prob"] * 20)
    print(f"{i:2}. {row['title'][:28]:<28} [{row['genre']:<11}] {row['year']} {row['like_prob'] * 100:.1f}% {bar}")

# 4. 다른 사람이면 추천이 얼마나 달라지나
other = recommend("50대이상", "F")
same = set(top["movie_id"]) & set(other["movie_id"])
print(f"50대이상 여성의 TOP 10과 겹치는 영화: {len(same)}편")
print("50대이상 여성 TOP 3:", other["title"].head(3).tolist())
