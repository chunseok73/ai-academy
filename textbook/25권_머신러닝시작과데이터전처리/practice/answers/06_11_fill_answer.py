# 25권 · 6 실습 11 해답: 새 영화 한 편을 모델 입력으로 바꾸기
prep = {
    "genre_map": {"Action": 0, "Comedy": 1, "Drama": 2, "Animation": 6},
    "age_map": {"10대": 1, "20대": 2, "30대": 3, "40대": 4, "50대이상": 5},
    "year_min": 1968,
    "year_max": 2022,
}


def to_input(genre, age, gender, year):
    g = prep["genre_map"].get(genre)
    a = prep["age_map"].get(age)
    if g is None or a is None:
        return None                                   # 전처리 정보에 없는 값
    s = 1 if gender == "M" else 0                     # 빈칸 1: 학습 때와 같이 M이 1
    yn = (year - prep["year_min"]) / (prep["year_max"] - prep["year_min"])  # 빈칸 2
    return [g, a, s, round(yn, 3)]


print("(1)", to_input("Action", "20대", "M", 2020))
print("(2)", to_input("Animation", "20대", "F", 1968))
print("(3)", to_input("Musical", "30대", "M", 2023))
