# 29권 · 6 실습 49 빈칸 완성: 전처리 정보를 json으로 저장하고 다시 읽기
import json
from pathlib import Path

import pandas as pd

df = pd.DataFrame({"genre": ["Drama", "Comedy", "Drama", "Action"],
                   "user_age": ["20대", "10대", "30대", "20대"],
                   "year": [1994, 2008, 2019, 2001]})
genre_map = {g: i for i, g in enumerate(df["genre"].unique())}
prep = {
    "genre_map": genre_map,
    "genre_names": {i: g for g, i in genre_map.items()},   # 번호 -> 장르 이름 (결과를 보여 줄 때)
    "year_min": int(df["year"].min()),                      # numpy int64는 json에 못 씀 -> int로
    "year_max": int(df["year"].max()),
    "memo": "20대 남성용",
}
path = Path(__file__).parent / "prep_test.json"
with open(path, "w", encoding="utf-8") as f:
    json.dump(prep, f, indent=2)                            # 빈칸 1: 한글을 그대로 저장
print(path.read_text(encoding="utf-8").splitlines()[-2])    # 파일의 memo 줄

with open(path, encoding="utf-8") as f:
    loaded = json.load(f)
names = loaded["genre_names"]                               # 빈칸 2: 번호 키를 int로 되돌리기
print([names.get(n, "?") for n in [0, 1, 2]])
path.unlink()                                               # 연습 파일은 지움
