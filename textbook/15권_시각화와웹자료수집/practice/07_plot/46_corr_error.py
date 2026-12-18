# 15권 · 3 실습 46 오류 재현: 글자 열이 있는 표로 corr()
import pandas as pd

df = pd.DataFrame({
    "total_bill": [16.99, 10.34, 21.01],
    "tip": [1.01, 1.66, 3.50],
    "sex": ["Female", "Male", "Male"],
})
print(df.corr())
