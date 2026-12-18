# 26권 · 영화 데이터 전처리 도우미 (25권 6 실습 12의 prepare를 둘로 나눔)
from pathlib import Path
import pandas as pd

FEATURES = ["genre_num", "age_num", "gender_num", "year_norm"]


def load():
    return pd.read_csv(Path(__file__).parent.parent / "data" / "movies_dataset.csv")


def make_prep(df):
    """전처리 정보를 df에서 만듭니다. 학습 데이터만 넣어야 합니다."""
    return {
        "genre_map": {g: i for i, g in enumerate(df["genre"].unique())},
        "age_map": {"10대": 1, "20대": 2, "30대": 3, "40대": 4, "50대이상": 5},
        "year_min": int(df["year"].min()),
        "year_max": int(df["year"].max()),
    }


def to_X(df, prep):
    """prep의 규칙으로 df를 숫자 4열의 표(X)로 바꿉니다."""
    out = pd.DataFrame(index=df.index)
    out["genre_num"] = df["genre"].map(prep["genre_map"])
    out["age_num"] = df["user_age"].map(prep["age_map"])
    out["gender_num"] = (df["user_gender"] == "M").astype(int)
    out["year_norm"] = (df["year"] - prep["year_min"]) / (prep["year_max"] - prep["year_min"])
    return out[FEATURES].values
