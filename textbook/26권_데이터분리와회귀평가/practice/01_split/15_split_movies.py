# 26권 · 6 실습 15 영화 데이터 8:2로 나누기(수업 tf03)
from sklearn.model_selection import train_test_split
from movie_prep import load

df = load()
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
print("(1) 전체", len(df), "→ 학습", len(train_df), "+ 시험", len(test_df))
print("(1) 시험 데이터 첫 3행의 원래 행 번호:", test_df.index[:3].tolist())

print("(2) 평점 평균  학습 {:.3f}  시험 {:.3f}".format(train_df["rating"].mean(), test_df["rating"].mean()))
print("(2) like 비율  학습 {:.3f}  시험 {:.3f}".format(train_df["like"].mean(), test_df["like"].mean()))

# (3) stratify: like의 비율을 학습·시험에 똑같이 맞춰 나누기
tr, te = train_test_split(df, test_size=0.2, random_state=42, stratify=df["like"])
print("(3) stratify 후 like 비율  학습 {:.4f}  시험 {:.4f}  전체 {:.4f}".format(
    tr["like"].mean(), te["like"].mean(), df["like"].mean()))

# (4) 학습에 나온 사용자가 시험에도 나오나
both = set(train_df["user_id"]) & set(test_df["user_id"])
print("(4) 학습과 시험에 모두 있는 사용자:", len(both), "명 /", df["user_id"].nunique(), "명")
