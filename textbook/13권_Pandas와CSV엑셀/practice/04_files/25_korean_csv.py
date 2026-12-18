# 13권 · 3 실습 25 한글 CSV와 인코딩: 저장한 인코딩으로 읽어야 합니다.
from pathlib import Path
import pandas as pd

OUT = Path(__file__).parent / "output"
OUT.mkdir(exist_ok=True)

df = pd.DataFrame({"이름": ["홍길동", "유관순"], "점수": [88, 64]})
df.to_csv(OUT / "members_utf8sig.csv", index=False, encoding="utf-8-sig")
df.to_csv(OUT / "members_cp949.csv", index=False, encoding="cp949")
for name in ["members_utf8sig.csv", "members_cp949.csv"]:
    print(name, "앞 3바이트:", (OUT / name).read_bytes()[:3])

print()
print("utf-8-sig 파일을 utf-8-sig로 읽기")
print(pd.read_csv(OUT / "members_utf8sig.csv", encoding="utf-8-sig"))
print()
print("cp949 파일을 cp949로 읽기")
print(pd.read_csv(OUT / "members_cp949.csv", encoding="cp949"))
print()
print("cp949 파일을 인코딩 지정 없이(utf-8로) 읽기")
try:
    pd.read_csv(OUT / "members_cp949.csv")
except UnicodeDecodeError as e:
    print("UnicodeDecodeError:", e)
