# 11 실습 5 · 벤치마킹 비교표: 물류 로봇이 흔히 갖춘 기능 vs 수업 로봇 vs 지금까지 만든 것 -> 새로 만들 것과 우선순위
# 값: 2 있음, 1 일부, 0 없음. 우선순위 M(꼭), S(되도록), C(시간이 남으면)
FEATURES = [  # (기능, 흔한 물류 로봇, 수업 로봇(LanderPi), 교재에서 만든 것, 어디서, 우선순위)
    ("지도 만들기와 자리 찾기", 2, 2, 1, "48·49권 연습용 Nav2", "M"),
    ("정해진 자리로 이동", 2, 2, 1, "49·52권 /nav_goal", "M"),
    ("물건 찾아 집기·놓기", 1, 2, 1, "51·52권 색 추적, 연습용 automatic_pick", "M"),
    ("말로 일 시키기", 0, 2, 2, "50·52권 LLM 답 -> 할 일", "S"),
    ("작업 대기열(여러 주문 차례로)", 2, 0, 1, "52권 transport 큐(한 번에 하나)", "M"),
    ("관제 화면에서 로봇 위치 보기", 2, 0, 0, "", "M"),
    ("주문·작업 기록 DB", 2, 0, 0, "7~10권 SQL, 40권 CRUD API", "M"),
    ("장애물 피하기", 2, 1, 0, "53권 벽에 막힘만", "S"),
    ("배터리 확인과 충전 자리로", 2, 1, 1, "47권 배터리 읽기", "C"),
    ("비상 정지", 2, 1, 0, "", "M"),
    ("로봇 여러 대 나눠 일하기", 2, 0, 0, "", "C"),
    ("작업 통계(시간, 성공률)", 2, 0, 1, "13~15권 pandas·그래프", "S"),
]
MARK = {2: "있음", 1: "일부", 0: "없음"}

print(f"{'기능':26} {'흔한 물류 로봇':8} {'수업 로봇':6} {'만든 것':6} 우선")
for name, market, robot, ours, where, pri in FEATURES:
    print(f"{name:26} {MARK[market]:10} {MARK[robot]:8} {MARK[ours]:7} {pri}")

todo = [(pri, name, ours, where) for name, market, robot, ours, where, pri in FEATURES if ours < 2]
print(f"\n새로 만들거나 넓힐 것 {len(todo)}가지 (우선순위 순)")
for pri, name, ours, where in sorted(todo, key=lambda t: ("MSC".index(t[0]), t[2])):
    start = f"  <- 출발점: {where}" if where else "  <- 처음부터"
    print(f"  [{pri}] {name}{start}")
m = sum(1 for t in todo if t[0] == "M")
print(f"\n꼭(M) {m}가지를 먼저. 구현 기간이 짧으면 C는 발표 자료에 '다음 계획'으로 적음")
