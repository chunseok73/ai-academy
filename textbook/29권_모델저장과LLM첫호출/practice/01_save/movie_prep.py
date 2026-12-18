# 29권 · 영화 데이터 도우미 (27·28권과 같음. rating은 입력에 넣지 않음)
from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

FEATURES = ["genre_num", "age_num", "gender_num", "year_norm"]
AGE_MAP = {"10대": 1, "20대": 2, "30대": 3, "40대": 4, "50대이상": 5}


def load():
    return pd.read_csv(Path(__file__).parent.parent / "data" / "movies_dataset.csv")


def make_prep(df):
    return {
        "genre_map": {g: i for i, g in enumerate(df["genre"].unique())},
        "age_map": AGE_MAP,
        "year_min": int(df["year"].min()),
        "year_max": int(df["year"].max()),
    }


def to_X(df, prep):
    out = pd.DataFrame(index=df.index)
    out["genre_num"] = df["genre"].map(prep["genre_map"])
    out["age_num"] = df["user_age"].map(prep["age_map"])
    out["gender_num"] = (df["user_gender"] == "M").astype(int)
    out["year_norm"] = (df["year"] - prep["year_min"]) / (prep["year_max"] - prep["year_min"])
    return out[FEATURES].values


def split_like():
    df = load()
    train_df, test_df = train_test_split(df, test_size=0.2, random_state=42, stratify=df["like"])
    prep = make_prep(train_df)
    return (to_X(train_df, prep), to_X(test_df, prep),
            train_df["like"].values, test_df["like"].values, prep, train_df)
