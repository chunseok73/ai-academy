# 11 실습 11 · 시나리오에서 뽑은 요구사항과, 처음 쓴 초안의 검사
from req_lib import check_req
from scenario_data import REQS

DRAFT = [  # 팀이 처음 쓴 초안(예시)
    ("F", "로봇이 말을 잘 알아듣는다"),
    ("F", "로봇은 물건을 집고 포장대에 놓아야 한다"),
    ("N", "관제 화면은 빠르게 바뀌어야 한다"),
    ("F", "관제 화면에서 주문을 보고 그리고 취소할 수 있어야 한다"),
    ("N", "비상 정지는 안전해야 한다"),
]
print("[초안 검사]")
for kind, text in DRAFT:
    bad = check_req(kind, text)
    print(f"  {kind} {text}")
    for b in bad:
        print(f"      -> {b}")
    if not bad:
        print("      -> 통과")

print("\n[고친 요구사항]")
fails = 0
for rid, kind, text, steps, how in REQS:
    bad = check_req(kind, text)
    fails += bool(bad)
    print(f"  {rid} {text}  (단계 {steps or '-'}, 확인: {how}){'  <- ' + '; '.join(bad) if bad else ''}")
print(f"\n기능 {sum(1 for r in REQS if r[1] == 'F')}개, 비기능 {sum(1 for r in REQS if r[1] == 'N')}개, 검사에 걸린 것 {fails}개")
