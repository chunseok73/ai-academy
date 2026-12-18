# 26권 · 6 실습 21 어디서 많이 틀리나
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from movie_prep import load, make_prep, to_X

df = load()
train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
prep = make_prep(train_df)                       # 전처리 정보는 학습 데이터로만
X_train, y_train = to_X(train_df, prep), train_df["rating"].values
X_test, y_test = to_X(test_df, prep), test_df["rating"].values

pred = LinearRegression().fit(X_train, y_train).predict(X_test)
result = pd.DataFrame({"title": test_df["title"].values, "genre": test_df["genre"].values,
                       "정답": y_test, "예측": pred.round(2)})
result["오차"] = (result["예측"] - result["정답"]).round(2)
print("(1) 시험 데이터 첫 5행")
print(result.head(5).to_string())

print("(2) 정답 평점별 평균 오차(예측 - 정답)와 개수")
g = result.groupby("정답")["오차"].agg(["mean", "count"])
print(g.round(2).to_string())
print("(3) 가장 크게 틀린 3행")
print(result.loc[result["오차"].abs().nlargest(3).index].to_string())
