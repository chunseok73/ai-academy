# 11 실습 9 해답: 팀 투표 CSV를 읽어 주제 순위 내기
# 확인: 01_plan 폴더에서  py 09_make_it_check.py ..\answers\11_09_vote_answer\vote.py
import csv
import statistics
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "01_plan"))   # plan_data.py가 있는 곳
from plan_data import CRITERIA  # noqa: E402

WEIGHTS = {name: w for name, (_, w) in CRITERIA.items()}


def read_totals(path):
    """CSV -> {주제: [팀원 총점, ...]}. 잘못된 줄은 건너뜀"""
    totals = {}
    with open(path, encoding="utf-8") as f:
        for row in csv.DictReader(f):
            values = [row.get(name, "").strip() for name in WEIGHTS]
            if not all(v.isdigit() and 1 <= int(v) <= 5 for v in values):
                print(f"건너뜀: 팀원 {row['팀원']}, 주제 {row['주제']}")
                continue
            total = sum(int(v) * w for v, w in zip(values, WEIGHTS.values()))
            totals.setdefault(row["주제"], []).append(total)
    return totals


def main(path):
    totals = read_totals(path)
    avg = {t: statistics.mean(v) for t, v in totals.items()}
    for rank, (topic, mean) in enumerate(sorted(avg.items(), key=lambda kv: (-round(kv[1], 2), kv[0])), 1):
        split = len(totals[topic]) > 1 and statistics.stdev(totals[topic]) >= 0.4
        print(f"{rank}위 {topic} {mean:.2f}" + (" (의견 갈림)" if split else ""))


if __name__ == "__main__":
    main(sys.argv[1])
