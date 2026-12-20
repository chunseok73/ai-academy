# 11 실습 17 확인: scope.py를 기능 CSV 다섯 가지로 실행해 출력 줄 비교   사용: py 17_make_it_check.py [scope.py 경로]
import csv
import subprocess
import sys
from pathlib import Path

from scenario_data import FEATURES

HERE = Path(__file__).resolve().parent
OUT = HERE / "_out"
OUT.mkdir(exist_ok=True)
scope = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "scope.py").resolve()
HEAD = ["기능", "우선", "가치", "날"]
ORDER = {"M": 0, "S": 1, "C": 2}


def write(name, rows):
    p = OUT / f"features_{name}.csv"
    with open(p, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([HEAD] + rows)
    return p


def expected(rows, people, days, focus=0.6, buffer=0.15):
    """정답 출력 줄 (README의 규칙 그대로)"""
    lines, good = [], []
    for name, pri, value, d in rows:
        if pri in ORDER and value.isdigit() and 1 <= int(value) <= 5 and d.isdigit() and int(d) > 0:
            good.append((name, pri, int(value), int(d)))
        else:
            lines.append(f"건너뜀: {name}")
    budget = people * days * focus * (1 - buffer)
    lines.append(f"예산 {budget:.1f}")
    used, inside, outside = 0, [], []
    for f in sorted(good, key=lambda f: (ORDER[f[1]], -f[2] / f[3])):
        if f[1] == "M" or used + f[3] <= budget:
            used += f[3]
            inside.append(f)
        else:
            outside.append(f)
    lines += [f"함 {p} {n} {d}" for n, p, v, d in inside] + [f"안 함 {p} {n} {d}" for n, p, v, d in outside]
    lines.append(f"쓴 날 {used} / {budget:.1f}" + (" (M만으로 넘침)" if used > budget else ""))
    return lines


base = [[n, p, str(v), str(d)] for n, p, v, d, _ in FEATURES]
bad = base[:6] + [["춤추기", "X", "3", "2"], ["노래", "S", "7", "1"], ["사진 찍기", "C", "3", "0"], ["청소", "S", "", "3"]]
tie = [["가", "M", "2", "2"], ["나", "S", "3", "3"], ["다", "S", "2", "2"], ["라", "C", "1", "1"]]
CASES = [("교재 예시 5명 26일", "base", base, (5, 26)), ("교재 예시 3명: M만으로 넘침", "base", base, (3, 26)),
         ("잘못된 줄 네 개는 건너뜀", "bad", bad, (4, 26)), ("가치/날이 같으면 파일 순서", "tie", tie, (1, 10)),
         ("집중 0.5, 여유 0 직접 주기", "base", base, (5, 26, 0.5, 0.0))]
files = {key: write(key, data) for _, key, data, _ in CASES}

ok = 0
good = scope.exists()
print(("통과 " if good else "다시 ") + f"scope.py가 있다 ({scope.name})")
ok += good
if good:
    for title, key, data, args in CASES:
        r = subprocess.run([sys.executable, "-X", "utf8", str(scope), str(files[key])] + [str(a) for a in args],
                           capture_output=True, text=True, encoding="utf-8", cwd=HERE, timeout=60)
        got = [line.rstrip() for line in r.stdout.strip().splitlines()]
        want = expected(data, *args)
        good = got == want
        ok += good
        print(("통과 " if good else "다시 ") + title)
        if not good:
            print("   나와야 함:", want[:3], "..." if len(want) > 3 else "")
            print("   나온 것  :", (got or [r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "(출력 없음)"])[:3])
print(f"{ok}/{len(CASES) + 1} 통과")
