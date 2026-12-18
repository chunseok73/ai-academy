# 28권 · 6 실습 41 모델 없이 추천하기: 인기 순과 나와 비슷한 사람들
from movie_prep import load
from sklearn.model_selection import train_test_split

df = load()
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42, stratify=df["like"])

# (1) 인기 순: 영화마다 좋아요 비율 (평가가 30건 이상인 영화만)
by_movie = train_df.groupby(["movie_id", "title"])["like"].agg(["mean", "count"])
popular = by_movie[by_movie["count"] >= 30].sort_values("mean", ascending=False)
print("(1) 좋아요 비율이 높은 영화 TOP 5")
print(popular.head(5).round(3).to_string())

# (2) 나와 같은 나이대·성별 사람들의 좋아요 비율
MY_AGE, MY_GENDER = "20대", "M"
mine = train_df[(train_df["user_age"] == MY_AGE) & (train_df["user_gender"] == MY_GENDER)]
by_mine = mine.groupby(["movie_id", "title"])["like"].agg(["mean", "count"])
by_mine = by_mine[by_mine["count"] >= 10].sort_values("mean", ascending=False)
print(f"(2) {MY_AGE} {MY_GENDER} {mine['user_id'].nunique()}명의 좋아요 비율 TOP 5")
print(by_mine.head(5).round(3).to_string())

# (3) 시험 데이터로 채점: 추천한 TOP 10 영화를 시험 데이터에서 실제로 좋아했나
for name, table in [("인기 순", popular), (f"{MY_AGE} {MY_GENDER} 순", by_mine)]:
    top_ids = table.head(10).index.get_level_values("movie_id")
    hit = test_df[test_df["movie_id"].isin(top_ids)]["like"].mean()
    print(f"(3) {name:8s} TOP 10 영화의 시험 데이터 좋아요 비율 {hit:.3f}")
print(f"(3) 전체 영화의 시험 데이터 좋아요 비율 {test_df['like'].mean():.3f}")
