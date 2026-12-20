# 11 실습 27 · 논리 모델: 한 표에 다 넣으면 생기는 문제를 보고, 표를 나눈 모델을 검사
from db_model import MODEL

# 처음 떠올리기 쉬운 '한 표' 설계: 작업 한 줄에 주문, 물건, 장소, 로봇을 모두 적음
ONE_TABLE = [
    # task, 주문시각, 물건, 색, 장소, 장소x, 장소y, 로봇, 상태
    (1, "09:10", "물", "빨강", "선반 A", 1.20, 0.50, "amr1", "완료"),
    (2, "09:12", "라면", "초록", "선반 B", 1.20, -0.50, "amr2", "진행"),
    (3, "09:15", "물", "빨강", "선반 A", 1.20, 0.50, "amr1", "대기"),
    (4, "09:20", "물", "빨강", "선반 A", 1.25, 0.50, "amr2", "대기"),   # 누가 x를 1.25로 잘못 적음
]
print("한 표 설계에서 같은 사실이 몇 번 적혔나")
facts = {}
for row in ONE_TABLE:
    facts.setdefault(("물건 색", row[2]), set()).add(row[3])
    facts.setdefault(("장소 좌표", row[4]), set()).add((row[5], row[6]))
for (kind, key), values in facts.items():
    n = sum(1 for r in ONE_TABLE if key in r)
    warn = "  <- 값이 서로 다름(고칠 때 한 곳만 고친 것)" if len(values) > 1 else ""
    print(f"  {kind} {key}: {n}번 적힘, 서로 다른 값 {len(values)}가지{warn}")
print("  선반 C에 물건(휴지)을 새로 두려면? 작업이 없으면 적을 곳이 없음(넣기 이상)")
print("  작업 2를 지우면? 라면이 선반 B에 있다는 사실도 사라짐(삭제 이상)")

print("\n나눈 모델(LERD): 사실 하나는 한 표의 한 곳에만")
problems = []
for table, cols in MODEL.items():
    for name, typ, key in cols:
        for k in filter(None, key.split(",")):
            if k.startswith("FK>"):
                t, c = k[3:].split(".")
                if t not in MODEL or c not in [x[0] for x in MODEL[t]]:
                    problems.append(f"{table}.{name}: 없는 {t}.{c}를 가리킴")
    pk = [c[0] for c in cols if "PK" in c[2]]
    fks = [f"{c[0]}->{c[2].split('FK>')[1]}" for c in cols if "FK>" in c[2]]
    if not pk:
        problems.append(f"{table}: 기본 키 없음")
    print(f"  {table:10} PK {pk}  FK {fks or '-'}  칸 {len(cols)}개")
print("검사:", problems or "모든 표에 기본 키가 있고, 모든 FK가 있는 칸을 가리킴")

print("\n한 표 설계의 칸이 어디로 갔나")
WHERE = {"주문시각": "orders.ordered_at", "물건": "item.name", "색": "item.color", "장소": "place.name",
         "장소x, 장소y": "place.x, place.y", "로봇": "robot.robot_id", "상태": "task.status"}
for k, v in WHERE.items():
    print(f"  {k:12} -> {v}")
