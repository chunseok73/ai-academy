# 13권 · 3 실습 17 Series: 이름표(index)가 붙은 1차원 데이터
import pandas as pd

print("pandas 버전:", pd.__version__)
heights = [170, 165, 185]
s1 = pd.Series(heights)
print(s1)
print("s1[0] =", s1[0])
print()

s2 = pd.Series(heights, index=["one", "two", "three"])
print(s2)
print("s2['two'] =", s2["two"])
print()

s3 = pd.Series({"tiger": 4, "lion": 8, "rabbit": 3})
print(s3)
print("index :", list(s3.index))
print("values:", s3.values)
print("2배   :", list(s3 * 2))
