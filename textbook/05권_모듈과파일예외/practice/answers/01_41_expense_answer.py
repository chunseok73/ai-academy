# 05권 · 1 실습 41 해답
from pathlib import Path

BASE = Path(__file__).parent.parent / "09_files"
totals = {}
with open(BASE / "expenses.txt", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        day, kind, amount = line.split(",")
        totals[kind] = totals.get(kind, 0) + int(amount)

all_total = 0
with open(BASE / "summary.txt", "w", encoding="utf-8") as out:
    for kind, amount in totals.items():
        print(kind, amount)
        out.write(f"{kind},{amount}\n")
        all_total += amount
    print("전체", all_total)
    out.write(f"전체,{all_total}\n")

print("저장한 파일:", (BASE / "summary.txt").name)
