# 11 실습 33 정답 · 표 설계 CSV를 검사하고 만드는 순서 정하기
# 사용: py schema_check.py 설계.csv
import csv
import sys

PREFIX = "study_py_"


def main(path):
    tables = {}                                   # 표 -> [(칸, 형식, 키)]  (파일에 처음 나온 순서)
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            tables.setdefault(r["표"].strip(), []).append((r["칸"].strip(), r["형식"].strip(), r["키"].strip()))
    columns = {t: {c[0] for c in cols} for t, cols in tables.items()}
    parents = {}
    for t, cols in tables.items():
        problems, ps = [], set()
        if not t.startswith(PREFIX):
            problems.append(f"{PREFIX}로 시작하지 않음")
        if not any("PK" in key.split(",") for _, _, key in cols):
            problems.append("기본 키 없음")
        for name, typ, key in cols:
            for k in key.split(","):
                if k.startswith("FK>"):
                    pt, pc = k[3:].split(".")
                    if pt in columns and pc in columns[pt]:
                        if pt != t:
                            ps.add(pt)
                    else:
                        problems.append(f"없는 참조 {pt}.{pc}")
        parents[t] = ps
        print(f"{t} 칸 {len(cols)}개 " + (f"문제: {'; '.join(problems)}" if problems else "문제 없음"))
    done, order = set(), []
    while len(order) < len(tables):
        ready = sorted(t for t in tables if t not in done and parents[t] <= done)
        if not ready:
            print("만드는 순서: 정할 수 없음(서로 참조)")
            return
        done.update(ready)
        order += ready
    print("만드는 순서: " + ", ".join(order))


if __name__ == "__main__":
    main(sys.argv[1])
