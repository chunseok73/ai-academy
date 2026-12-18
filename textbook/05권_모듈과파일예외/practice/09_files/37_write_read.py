# 05권 · 1 실습 37 파일 쓰기와 읽기: 이 파일과 같은 폴더에 memo.txt를 만듭니다.
from pathlib import Path

BASE = Path(__file__).parent
memo = BASE / "memo.txt"

with open(memo, "w", encoding="utf-8") as f:
    f.write("첫 줄입니다.\n")
    f.write("둘째 줄입니다.\n")

with open(memo, "a", encoding="utf-8") as f:
    f.write("추가한 줄입니다.\n")

with open(memo, "r", encoding="utf-8") as f:
    text = f.read()
print(repr(text))

with open(memo, "r", encoding="utf-8") as f:
    for no, line in enumerate(f, 1):
        print(no, line.strip())
