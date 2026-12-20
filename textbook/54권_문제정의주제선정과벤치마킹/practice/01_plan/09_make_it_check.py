# 11 실습 9 확인: vote.py를 CSV 다섯 가지로 실행해 출력 줄 비교   사용: py 09_make_it_check.py [vote.py 경로]
import csv
import statistics
import subprocess
import sys
from pathlib import Path

from plan_data import CRITERIA, SCORES

HERE = Path(__file__).resolve().parent
OUT = HERE / "_out"
OUT.mkdir(exist_ok=True)
vote = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "vote.py").resolve()
NAMES = list(CRITERIA)
W = [w for _, w in CRITERIA.values()]
HEAD = ["팀원", "주제"] + NAMES


def base_rows():
    return [["ABCDEFG"[i], topic] + [str(v) for v in row] for topic, rows in SCORES.items() for i, row in enumerate(rows)]


def write(name, rows):
    p = OUT / f"votes_{name}.csv"
    with open(p, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([HEAD] + rows)
    return p


def expected(rows):
    """정답 출력 줄 (README의 규칙 그대로)"""
    lines, totals = [], {}
    for r in rows:
        vals = r[2:]
        if not all(v.isdigit() and 1 <= int(v) <= 5 for v in vals):
            lines.append(f"건너뜀: 팀원 {r[0]}, 주제 {r[1]}")
            continue
        totals.setdefault(r[1], []).append(sum(int(v) * w for v, w in zip(vals, W)))
    avg = {t: statistics.mean(v) for t, v in totals.items()}
    for k, (t, m) in enumerate(sorted(avg.items(), key=lambda kv: (-round(kv[1], 2), kv[0])), 1):
        split = len(totals[t]) > 1 and statistics.stdev(totals[t]) >= 0.4
        lines.append(f"{k}위 {t} {m:.2f}" + (" (의견 갈림)" if split else ""))
    return lines


rows = base_rows()
six = [r[:] for r in rows]
six[8][4] = "6"                                     # 제조의 B: 6점
blank = [r[:] for r in rows]
blank[15][6] = ""                                   # 주방/서빙의 B: 빈 칸
tie = [["A", "나 주제"] + ["4"] * 5, ["B", "나 주제"] + ["4"] * 5,
       ["A", "가 주제"] + ["4"] * 5, ["B", "가 주제"] + ["4"] * 5, ["A", "다 주제"] + ["5"] * 5]
split = [["A", "협동"] + ["5"] * 5, ["B", "협동"] + ["2"] * 5, ["A", "물류"] + ["4"] * 5, ["B", "물류"] + ["4"] * 5]
CASES = [("기본 다섯 주제의 순위와 총점", "base", rows), ("6점 줄은 건너뜀", "six", six),
         ("빈 칸 줄은 건너뜀", "blank", blank), ("평균이 같으면 이름 순", "tie", tie), ("의견 갈림 표시", "split", split)]
files = {key: write(key, data) for _, key, data in CASES}

ok = 0
good = vote.exists()
print(("통과 " if good else "다시 ") + f"vote.py가 있다 ({vote.name})")
ok += good
if good:
    for title, key, data in CASES:
        r = subprocess.run([sys.executable, "-X", "utf8", str(vote), str(files[key])], capture_output=True, text=True,
                           encoding="utf-8", cwd=HERE, timeout=60)
        got = [line.rstrip() for line in r.stdout.strip().splitlines()]
        want = expected(data)
        good = got == want
        ok += good
        print(("통과 " if good else "다시 ") + title)
        if not good:
            print("   나와야 함:", want[:3], "..." if len(want) > 3 else "")
            print("   나온 것  :", (got or [r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "(출력 없음)"])[:3])
print(f"{ok}/6 통과")
