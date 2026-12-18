# 05권 · 1 실습 40 빈칸 완성: 잘못된 줄은 건너뛰고 올바른 점수만 평균을 냅니다.
from pathlib import Path

BASE = Path(__file__).parent
scores = {}
skipped = []
with open(BASE / "scores.txt", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if line == "":
            continue
        name, value = line.split(",")
        try:
            scores[name] = None          # 빈칸 1: value를 정수로
        except None:                     # 빈칸 2: 어떤 오류를 잡을까요?
            skipped.append(line)

print("읽은 점수:", scores)
print("건너뛴 줄:", skipped)
print("평균:", sum(scores.values()) / len(scores))
