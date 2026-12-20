# 11 실습 25 정답 · 연결 CSV를 읽어 구성요소마다 들어오고 나가는 연결과 흐르는 양을 정리
# 사용: py links.py 연결.csv
import csv
import sys

KINDS = {"REST", "WebSocket", "SQL", "HTTP", "ROS topic", "ROS action", "ROS service"}


def number(v):
    try:
        x = float(v)
    except ValueError:
        return None
    return x if x > 0 else None


def main(path):
    links = []
    with open(path, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            size, hz = number(r["크기"]), number(r["횟수"])
            if r["방식"] in KINDS and size and hz and r["보내는쪽"] and r["받는쪽"]:
                links.append((r["ID"], r["보내는쪽"], r["받는쪽"], r["방식"], size * hz))
            else:
                print(f"건너뜀: {r['ID']}")
    names = sorted({l[1] for l in links} | {l[2] for l in links})
    print(f"구성요소 {len(names)}개, 연결 {len(links)}개")
    for n in names:
        inn = sum(1 for l in links if l[2] == n and l[1] != n)
        out = sum(1 for l in links if l[1] == n and l[2] != n)
        print(f"{n} 들어옴 {inn} 나감 {out}" + (" (한쪽만 있음)" if inn == 0 or out == 0 else ""))
    if links:
        b = max(links, key=lambda l: l[4])
        print(f"가장 바쁜 연결 {b[0]} {b[1]}->{b[2]} {b[4]:.0f} B/s")
    print(f"합계 {sum(l[4] for l in links):.0f} B/s")


if __name__ == "__main__":
    main(sys.argv[1])
