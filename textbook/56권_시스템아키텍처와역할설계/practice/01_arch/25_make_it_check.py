# 11 실습 25 확인: links.py를 연결 CSV 네 가지로 실행해 출력 줄 비교   사용: py 25_make_it_check.py [links.py 경로]
import csv
import subprocess
import sys
from pathlib import Path

from arch_data import LINKS

HERE = Path(__file__).resolve().parent
OUT = HERE / "_out"
OUT.mkdir(exist_ok=True)
prog = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "links.py").resolve()
HEAD = ["ID", "보내는쪽", "받는쪽", "방식", "내용", "크기", "횟수"]
KINDS = {"REST", "WebSocket", "SQL", "HTTP", "ROS topic", "ROS action", "ROS service"}


def write(name, rows):
    p = OUT / f"links_{name}.csv"
    with open(p, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([HEAD] + rows)
    return p


def num(v):
    try:
        x = float(v)
    except ValueError:
        return None
    return x if x > 0 else None


def expected(rows):
    """정답 출력 줄 (README의 규칙 그대로)"""
    lines, links = [], []
    for lid, a, b, kind, text, size, hz in rows:
        s, h = num(size), num(hz)
        if kind in KINDS and s and h and a and b:
            links.append((lid, a, b, kind, s * h))
        else:
            lines.append(f"건너뜀: {lid}")
    names = sorted({l[1] for l in links} | {l[2] for l in links})
    lines.append(f"구성요소 {len(names)}개, 연결 {len(links)}개")
    for n in names:
        i = sum(1 for l in links if l[2] == n and l[1] != n)
        o = sum(1 for l in links if l[1] == n and l[2] != n)
        lines.append(f"{n} 들어옴 {i} 나감 {o}" + (" (한쪽만 있음)" if i == 0 or o == 0 else ""))
    if links:
        b = max(links, key=lambda l: l[4])
        lines.append(f"가장 바쁜 연결 {b[0]} {b[1]}->{b[2]} {b[4]:.0f} B/s")
    lines.append(f"합계 {sum(l[4] for l in links):.0f} B/s")
    return lines


base = [[str(v) for v in l] for l in LINKS]
bad = base[:5] + [["X1", "web", "api", "FTP", "", "10", "1"], ["X2", "web", "api", "REST", "", "-5", "1"],
                  ["X3", "web", "", "REST", "", "10", "1"], ["X4", "web", "api", "REST", "", "열", "1"]]
small = [["A", "cam", "ai", "ROS topic", "", "1000", "30"], ["B", "ai", "web", "WebSocket", "", "200", "2"]]
selfloop = [["S", "robot", "robot", "ROS topic", "", "500", "5"], ["T", "robot", "web", "REST", "", "100", "1"]]
CASES = [("교재 예시 연결 15개", "base", base), ("잘못된 줄 네 개는 건너뜀", "bad", bad),
         ("한쪽만 있는 구성요소 표시", "small", small), ("자기 자신으로 가는 연결은 세지 않음", "self", selfloop)]
files = {key: write(key, data) for _, key, data in CASES}

ok = 0
good = prog.exists()
print(("통과 " if good else "다시 ") + f"links.py가 있다 ({prog.name})")
ok += good
if good:
    for title, key, data in CASES:
        r = subprocess.run([sys.executable, "-X", "utf8", str(prog), str(files[key])], capture_output=True, text=True,
                           encoding="utf-8", cwd=HERE, timeout=60)
        got = [line.rstrip() for line in r.stdout.strip().splitlines()]
        want = expected(data)
        good = got == want
        ok += good
        print(("통과 " if good else "다시 ") + title)
        if not good:
            print("   나와야 함:", want[:3], "..." if len(want) > 3 else "")
            print("   나온 것  :", (got or [r.stderr.strip().splitlines()[-1] if r.stderr.strip() else "(출력 없음)"])[:3])
print(f"{ok}/{len(CASES) + 1} 통과")
