# 11 실습 34 · 가장 작은 동작부터: 세로로 자른 조각(slice) 계획
# 구성요소마다 다 만든 뒤 합치지 않고, 처음부터 끝까지 이어진 '걷는 뼈대'를 먼저 세운 뒤 가짜를 하나씩 진짜로 바꿉니다.
COMPONENTS = ["api", "planner", "checker", "store", "robot", "web"]
# 조각: (이름, 날짜 목표, {구성요소: 가짜/진짜/없음}, 이 조각으로 확인하는 요구사항)
SLICES = [
    ("v0 걷는 뼈대", "12/18", {"api": "진짜", "planner": "가짜", "checker": "진짜", "store": "메모리", "robot": "가짜", "web": "없음"},
     ["F-03", "F-04", "F-05"]),
    ("v1 진짜 LLM", "12/23", {"api": "진짜", "planner": "진짜", "checker": "진짜", "store": "메모리", "robot": "가짜", "web": "없음"},
     ["F-02", "F-03"]),
    ("v2 진짜 DB", "12/29", {"api": "진짜", "planner": "진짜", "checker": "진짜", "store": "진짜", "robot": "가짜", "web": "가짜"},
     ["F-05", "F-01"]),
    ("v3 시뮬레이션 로봇", "1/06", {"api": "진짜", "planner": "진짜", "checker": "진짜", "store": "진짜", "robot": "시뮬", "web": "진짜"},
     ["F-06", "F-07", "N-01", "F-10"]),
    ("v4 진짜 로봇", "1/15", {"api": "진짜", "planner": "진짜", "checker": "진짜", "store": "진짜", "robot": "진짜", "web": "진짜"},
     ["F-08", "N-02", "N-03", "N-04"]),
]
MARK = {"진짜": "■", "가짜": "□", "메모리": "□", "시뮬": "▣", "없음": "·"}

print(f"{'조각':14} {'목표':5} " + " ".join(f"{c:7}" for c in COMPONENTS) + "  확인하는 요구사항")
for name, due, parts, reqs in SLICES:
    print(f"{name:14} {due:5} " + " ".join(f"{MARK[parts[c]]} {parts[c]:5}" for c in COMPONENTS) + "  " + ", ".join(reqs))
print("■ 진짜  □ 가짜(정해진 답)  ▣ 시뮬레이션  · 아직 없음")

covered = sorted({r for *_, reqs in SLICES for r in reqs})
print(f"\n다섯 조각이 확인하는 요구사항 {len(covered)}개: {', '.join(covered)}")
ALL = {f"F-{i:02d}" for i in range(1, 11)} | {f"N-0{i}" for i in range(1, 6)}
print("빠진 요구사항:", sorted(ALL - set(covered)))
for i in range(1, len(SLICES)):
    changed = [c for c in COMPONENTS if SLICES[i][2][c] != SLICES[i - 1][2][c]]
    print(f"{SLICES[i - 1][0]} -> {SLICES[i][0]}: 바꾸는 것 {len(changed)}개 {changed}")
