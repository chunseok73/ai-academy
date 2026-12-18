# 29권 · 6 실습 48 학습 없이 파일만으로 추천하기(수업 tf07 9)
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import json
from pathlib import Path

import pandas as pd
import tensorflow as tf

SAVE = Path(__file__).parent / "saved"
DATA = Path(__file__).parent.parent / "data" / "movies_dataset.csv"

# 프로그램이 시작할 때 한 번만 불러옴
model = tf.keras.models.load_model(SAVE / "movie_model.keras")
with open(SAVE / "preprocess.json", encoding="utf-8") as f:
    prep = json.load(f)
movies = pd.read_csv(DATA)[["movie_id", "title", "genre", "year"]].drop_duplicates()


def encode(m, age, gender):
    """preprocess.json의 정보만으로 입력 4개를 만든다"""
    x = pd.DataFrame({
        "genre_num": m["genre"].map(prep["genre_map"]),
        "age_num": prep["age_map"][age],
        "gender_num": 1 if gender == "M" else 0,
        "year_norm": (m["year"] - prep["year_min"]) / (prep["year_max"] - prep["year_min"]),
    })
    return x[prep["features"]].values


def recommend(age, gender, k=5):
    m = movies.copy()
    m["like_prob"] = model.predict(encode(m, age, gender), verbose=0).ravel()
    # 같은 제목이 두 번 등록된 영화는 확률이 높은 쪽 하나만 남김(수업 tf07)
    return m.sort_values("like_prob", ascending=False).drop_duplicates("title").head(k)


for age, gender in [("20대", "M"), ("30대", "F")]:
    print(f"=== [불러온 모델] {age} {gender} 추천 TOP 5 ===")
    for i, (_, row) in enumerate(recommend(age, gender).iterrows(), 1):
        print(f"{i}. {row['title'][:28]:<28} [{row['genre']:<11}] {row['like_prob'] * 100:.1f}%")
print("학습 없이 파일만으로 추천 완료")
