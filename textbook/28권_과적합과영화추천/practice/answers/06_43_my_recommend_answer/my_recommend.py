# 28권 · 6 실습 43 해답 예: 같은 나이대·성별 그룹의 좋아요 비율로 추천
def group_top(df, age, gender, k=5):
    group = df[(df["user_age"] == age) & (df["user_gender"] == gender)]
    table = group.groupby("title")["like"].agg(["mean", "count"])
    table = table[table["count"] >= 10].reset_index()
    table = table.sort_values(["mean", "title"], ascending=[False, True])
    return table["title"].head(k).tolist()
