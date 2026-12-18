# 25권 · 6 실습 8 문자를 숫자로 바꾸기(인코딩)
from pathlib import Path
import pandas as pd

df = pd.read_csv(Path(__file__).parent.parent / "data" / "movies_dataset.csv")

# (1) 장르: 처음 나온 순서대로 0, 1, 2, ... (Label Encoding)
genre_map = {g: i for i, g in enumerate(df["genre"].unique())}
print("(1)", genre_map)
df["genre_num"] = df["genre"].map(genre_map)

# (2) 나이대: 순서가 있으므로 직접 정한 번호
age_map = {"10대": 1, "20대": 2, "30대": 3, "40대": 4, "50대이상": 5}
df["age_num"] = df["user_age"].map(age_map)

# (3) 성별: M이면 1, F이면 0
df["gender_num"] = (df["user_gender"] == "M").astype(int)
print("(3)", df[["genre", "genre_num", "user_age", "age_num", "user_gender", "gender_num"]].head(4).to_string())

# (4) 사전에 없는 값은 NaN이 됩니다
s = pd.Series(["Action", "Musical"]).map(genre_map)
print("(4) Action, Musical →", s.tolist())

# (5) 행 순서가 바뀌면 unique() 순서도 바뀝니다
shuffled = df.sample(frac=1, random_state=1)
print("(5) 섞은 뒤:", {g: i for i, g in enumerate(shuffled["genre"].unique())})
