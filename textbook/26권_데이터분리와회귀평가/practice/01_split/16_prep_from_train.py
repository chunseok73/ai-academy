# 26권 · 6 실습 16 전처리 정보는 학습 데이터로만 만들기
from sklearn.model_selection import train_test_split
from movie_prep import load, make_prep, to_X

df = load()
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)

p_all = make_prep(df)                 # (잘못) 시험 데이터까지 보고 만든 정보
p_train = make_prep(train_df)         # (바름) 학습 데이터만 보고 만든 정보
print("(1) 연도 범위  전체:", p_all["year_min"], "~", p_all["year_max"],
      "  학습만:", p_train["year_min"], "~", p_train["year_max"])
print("(2) 장르 번호  전체:", list(p_all["genre_map"])[:4], "...")
print("(2) 장르 번호  학습만:", list(p_train["genre_map"])[:4], "...")

X_test = to_X(test_df, p_train)
print("(3) 시험 데이터 X 모양:", X_test.shape, " 빈 값:", int((X_test != X_test).sum()))
print("(3) 시험 데이터 year_norm 범위: {:.3f} ~ {:.3f}".format(X_test[:, 3].min(), X_test[:, 3].max()))
