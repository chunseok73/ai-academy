# 13권 · 3 실습 19 열 추가, 조건으로 고르기, 정렬
import pandas as pd

df = pd.DataFrame({
    "no": [10, 20, 30, 40],
    "name": ["홍길동", "이순신", "강감찬", "유관순"],
    "score": [88, 95, 72, 64],
})
df["name_len"] = df["name"].apply(len)       # 열 추가: 이름 글자 수
df["pass"] = df["score"] >= 70               # 열 추가: 비교 결과(True/False)
print(df)
print()

print("score 80 이상")
print(df[df["score"] >= 80])
print()

print("score 높은 순")
print(df.sort_values(by="score", ascending=False))
print()

print("no를 index로")
print(df.set_index("no").loc[30])
