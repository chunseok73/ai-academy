# 25권 · 6 실습 12 해답 예: 영화 데이터 전처리 함수
def prepare(df):
    prep = {
        "genre_map": {g: i for i, g in enumerate(df["genre"].unique())},
        "age_map": {"10대": 1, "20대": 2, "30대": 3, "40대": 4, "50대이상": 5},
        "year_min": int(df["year"].min()),
        "year_max": int(df["year"].max()),
    }
    df["genre_num"] = df["genre"].map(prep["genre_map"])
    df["age_num"] = df["user_age"].map(prep["age_map"])
    df["gender_num"] = (df["user_gender"] == "M").astype(int)
    df["year_norm"] = (df["year"] - prep["year_min"]) / (prep["year_max"] - prep["year_min"])
    X = df[["genre_num", "age_num", "gender_num", "year_norm"]].values
    y = df["rating"].values
    return X, y, prep
