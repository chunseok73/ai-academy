# 11 실습 33 확인: schema_check.py를 설계 CSV 네 가지로 실행해 출력 줄 비교   사용: py 33_make_it_check.py [schema_check.py 경로]
import csv
import subprocess
import sys
from pathlib import Path

from db_model import MODEL

HERE = Path(__file__).resolve().parent
OUT = HERE / "_out"
OUT.mkdir(exist_ok=True)
prog = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "schema_check.py").resolve()
P = "study_py_"


def write(name, rows):
    p = OUT / f"schema_{name}.csv"
    with open(p, "w", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows([["표", "칸", "형식", "키"]] + rows)
    return p


def rows_of(model):
    out = []
    for t, cols in model.items():
        for name, typ, key in cols:
            key = ",".join(k if not k.startswith("FK>") else "FK>" + P + k[3:] for k in key.split(",")) if key else ""
            out.append([P + t, name, typ, key])
    return out


def expected(rows):
    """정답 출력 줄 (README의 규칙 그대로)"""
    tables = {}
    for t, c, typ, key in rows:
        tables.setdefault(t, []).append((c, typ, key))
    cols = {t: {c[0] for c in v} for t, v in tables.items()}
    lines, parents = [], {}
    for t, v in tables.items():
        probs, ps = [], set()
        if not t.startswith(P):
            probs.append(f"{P}로 시작하지 않음")
        if not any("PK" in k.split(",") for _, _, k in v):
            probs.append("기본 키 없음")
        for c, typ, key in v:
            for k in key.split(","):
                if k.startswith("FK>"):
                    pt, pc = k[3:].split(".")
                    if pt in cols and pc in cols[pt]:
                        if pt != t:
                            ps.add(pt)
                    else:
                        probs.append(f"없는 참조 {pt}.{pc}")
        parents[t] = ps
        lines.append(f"{t} 칸 {len(v)}개 " + (f"문제: {'; '.join(probs)}" if probs else "문제 없음"))
    done, order = set(), []
    while len(order) < len(tables):
        ready = sorted(t for t in tables if t not in done and parents[t] <= done)
        if not ready:
            return lines + ["만드는 순서: 정할 수 없음(서로 참조)"]
        done.update(ready)
        order += ready
    return lines + ["만드는 순서: " + ", ".join(order)]


base = rows_of(MODEL)
bad = [r[:] for r in base]
bad[0][3] = ""                                           # place의 PK를 빼먹음
bad[7][3] = "FK>study_py_places.place_id"               # item.place_id가 없는 표를 가리킴
bad += [["robot_memo", "memo_id", "INT", "PK"]]         # study_py_가 없는 이름
loop = [["study_py_a", "id", "INT", "PK"], ["study_py_a", "b_id", "INT", "FK>study_py_b.id"],
        ["study_py_b", "id", "INT", "PK"], ["study_py_b", "a_id", "INT", "FK>study_py_a.id"]]
selfref = [["study_py_node", "id", "INT", "PK"], ["study_py_node", "parent_id", "INT", "FK>study_py_node.id"]]
CASES = [("교재 예시 일곱 표", "base", base), ("문제 세 가지를 찾음", "bad", bad),
         ("서로 참조하면 순서를 못 정함", "loop", loop), ("자기 자신 참조는 순서에 걸리지 않음", "self", selfref)]
files = {key: write(key, data) for _, key, data in CASES}

ok = 0
good = prog.exists()
print(("통과 " if good else "다시 ") + f"schema_check.py가 있다 ({prog.name})")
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
