# 13권 · 3 실습 28 해답
from pathlib import Path
import pandas as pd

OUT = Path(__file__).parent.parent / "04_files" / "output"
OUT.mkdir(exist_ok=True)

df = pd.DataFrame({"이름": ["민수", "철수", "영희"], "나이": [21, 25, 23]})
df.to_excel(OUT / "members.xlsx", sheet_name="회원", index=False)

back = pd.read_excel(OUT / "members.xlsx", sheet_name="회원")
print(back)
count = len(back[back["나이"] >= 23])
print(f"23세 이상: {count}명")
