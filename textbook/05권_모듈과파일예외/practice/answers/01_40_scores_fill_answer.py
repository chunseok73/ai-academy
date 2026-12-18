# 05권 · 1 실습 40 해답
from pathlib import Path

BASE = Path(__file__).parent.parent / "09_files"
scores = {}
skipped = []
with open(BASE / "scores.txt", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue
        name, value = line.split(",")
        try:
            scores[name] = int(value)
        except ValueError:
            skipped.append(line)

print("읽은 점수:", scores)
print("건너뛴 줄:", skipped)
print("평균:", sum(scores.values()) / len(scores))
