# 11 실습 17 정답 · 기능 목록 CSV와 팀 용량으로 이번 범위 고르기
# 사용: py scope.py 기능.csv 사람수 작업일 [집중비율=0.6] [여유몫=0.15]
import csv
import sys

ORDER = {"M": 0, "S": 1, "C": 2}


def read_features(path):
    rows = []
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            pri, value, days = r["우선"].strip(), r["가치"].strip(), r["날"].strip()
            if (pri in ORDER and value.isdigit() and 1 <= int(value) <= 5
                    and days.isdigit() and int(days) > 0):
                rows.append((r["기능"], pri, int(value), int(days)))
            else:
                print(f"건너뜀: {r['기능']}")
    return rows


def main(argv):
    path, people, days = argv[1], int(argv[2]), int(argv[3])
    focus = float(argv[4]) if len(argv) > 4 else 0.6
    buffer = float(argv[5]) if len(argv) > 5 else 0.15
    features = read_features(path)
    budget = people * days * focus * (1 - buffer)
    print(f"예산 {budget:.1f}")
    ranked = sorted(features, key=lambda f: (ORDER[f[1]], -f[2] / f[3]))
    used, inside, outside = 0, [], []
    for f in ranked:
        if f[1] == "M" or used + f[3] <= budget:
            used += f[3]
            inside.append(f)
        else:
            outside.append(f)
    for name, pri, value, d in inside:
        print(f"함 {pri} {name} {d}")
    for name, pri, value, d in outside:
        print(f"안 함 {pri} {name} {d}")
    print(f"쓴 날 {used} / {budget:.1f}" + (" (M만으로 넘침)" if used > budget else ""))


if __name__ == "__main__":
    main(sys.argv)
