# 28권 · 6 실습 42 해답: 확률이 높은 영화 TOP 3 고르기
import pandas as pd

rows = pd.DataFrame({
    "movie_id": [1, 2, 2, 3, 4, 5, 5, 6],
    "title": ["Up", "Heat", "Heat", "Coco", "Saw", "Alien", "Alien", "Rocky"],
    "like_prob": [0.71, 0.55, 0.55, 0.80, 0.32, 0.64, 0.64, 0.58],
})                                                  # 평가 행에서 만든 표라 같은 영화가 두 번 나옴

movies = rows.drop_duplicates()                     # 빈칸 1: 같은 행은 하나만
top3 = movies.sort_values("like_prob", ascending=False).head(3)  # 빈칸 2: 내림차순
print(top3["title"].tolist())
print("행 수:", len(movies))
