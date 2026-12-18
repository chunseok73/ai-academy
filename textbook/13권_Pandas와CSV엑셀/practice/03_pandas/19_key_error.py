# 13권 · 3 실습 19 일부러 만든 오류: 열 이름은 정확히 같아야 합니다.
import pandas as pd

df = pd.DataFrame({"name": ["홍길동", "이순신"], "score": [88, 95]})
print(df["Score"])
