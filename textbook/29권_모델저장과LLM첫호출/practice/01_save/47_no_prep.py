# 29권 · 6 실습 47 전처리 정보를 저장하지 않으면 생기는 일
import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "2"      # TensorFlow의 시작 안내 메시지를 줄임
os.environ["TF_ENABLE_ONEDNN_OPTS"] = "0"     # 실행할 때마다 계산 순서가 같도록
import json
from pathlib import Path

import pandas as pd
import tensorflow as tf
from movie_prep import load, to_X

SAVE = Path(__file__).parent / "saved"
model = tf.keras.models.load_model(SAVE / "movie_model.keras")
with open(SAVE / "preprocess.json", encoding="utf-8") as f:
    saved = json.load(f)

# 한 달 뒤 받은 데이터: 같은 영화·같은 사람이지만 행의 순서가 다름(제목 순으로 정렬되어 옴)
new_df = load().sort_values(["title", "user_id"]).reset_index(drop=True)
remade = {g: i for i, g in enumerate(new_df["genre"].unique())}     # 수업 코드처럼 다시 만들면
print("저장한 번호   :", dict(list(saved["genre_map"].items())[:4]))
print("다시 만든 번호:", dict(list(remade.items())[:4]))
diff = [g for g in saved["genre_map"] if saved["genre_map"][g] != remade[g]]
print(f"번호가 바뀐 장르 {len(diff)}개 / {len(saved['genre_map'])}개")

movies = new_df[["title", "genre", "year"]].drop_duplicates().copy()
movies["user_age"], movies["user_gender"] = "20대", "M"
wrong = dict(saved, genre_map=remade)                                # 번호만 다시 만든 것
movies["ok"] = model.predict(to_X(movies, saved), verbose=0).ravel()
movies["bad"] = model.predict(to_X(movies, wrong), verbose=0).ravel()
for col, name in [("ok", "저장한 정보"), ("bad", "다시 만든 번호")]:
    top = movies.sort_values(col, ascending=False).head(3)
    print(f"{name:8s} TOP 3:", [f"{t} ({g})" for t, g in zip(top["title"], top["genre"])])
gap = (movies["ok"] - movies["bad"]).abs()
print(f"같은 영화의 확률 차이: 평균 {gap.mean() * 100:.1f}%p, 최대 {gap.max() * 100:.1f}%p")
