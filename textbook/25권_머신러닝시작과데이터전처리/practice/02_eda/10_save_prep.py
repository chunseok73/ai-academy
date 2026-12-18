# 25권 · 6 실습 10 전처리 정보 저장하고 새 데이터에 쓰기
import json
from pathlib import Path
import pandas as pd

DATA = Path(__file__).parent.parent / "data"
df = pd.read_csv(DATA / "movies_dataset.csv")

# (1) 학습 데이터에서 만든 전처리 정보
prep = {
    "genre_map": {g: i for i, g in enumerate(df["genre"].unique())},
    "age_map": {"10대": 1, "20대": 2, "30대": 3, "40대": 4, "50대이상": 5},
    "year_min": int(df["year"].min()),
    "year_max": int(df["year"].max()),
}
out = Path(__file__).parent / "preprocess.json"
out.write_text(json.dumps(prep, ensure_ascii=False, indent=1), encoding="utf-8")
print("(1) 저장:", out.name, out.stat().st_size, "바이트")

# (2) 다시 읽어서 새 데이터를 같은 규칙으로 바꾸기
prep2 = json.loads(out.read_text(encoding="utf-8"))
new = pd.read_csv(DATA / "new_movies.csv")
new["genre_num"] = new["genre"].map(prep2["genre_map"])
new["age_num"] = new["user_age"].map(prep2["age_map"])
new["gender_num"] = (new["user_gender"] == "M").astype(int)
new["year_norm"] = (new["year"] - prep2["year_min"]) / (prep2["year_max"] - prep2["year_min"])
cols = ["genre_num", "age_num", "gender_num", "year_norm"]
print("(2)")
print(new[["title"] + cols].round(3).to_string())

# (3) 바꿀 수 없던 행 찾기
bad = new[new[cols].isna().any(axis=1)]
print("(3) 모델에 넣을 수 없는 행:", bad["title"].tolist())
