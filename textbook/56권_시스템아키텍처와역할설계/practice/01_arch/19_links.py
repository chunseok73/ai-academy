# 11 실습 19 · 연결 표: 주고받기를 모두 나르는가, 얼마나 많이 흐르는가, 비상 정지는 0.5초 안에 닿는가
from collections import defaultdict

from arch_data import HANDOFF_LINKS, HANDOFFS, LATENCY_MS, LINKS

BY_ID = {l[0]: l for l in LINKS}

print("주고받기 -> 연결")
missing = []
for step, src, dst, what in HANDOFFS:
    ids = HANDOFF_LINKS.get(step, [])
    path = " -> ".join(f"{BY_ID[i][1]}>{BY_ID[i][2]}({BY_ID[i][3]})" for i in ids if i in BY_ID)
    print(f"  {step:2}단계 {src}->{dst} {what}: {path or '없음!'}")
    if not ids or any(i not in BY_ID for i in ids):
        missing.append(step)
print("연결이 없는 주고받기:", missing or "없음")
unused = [l[0] for l in LINKS if not any(l[0] in ids for ids in HANDOFF_LINKS.values())]
print("어느 주고받기에도 안 쓰인 연결:", unused, "(시나리오 밖에서 필요한 연결인지 확인)")

print("\n방식별 연결 수와 흐르는 양")
amount = defaultdict(float)
count = defaultdict(int)
for lid, a, b, kind, text, size, hz in LINKS:
    amount[kind] += size * hz
    count[kind] += 1
for kind in sorted(amount, key=amount.get, reverse=True):
    print(f"  {kind:10} {count[kind]}개  {amount[kind]:8.1f} B/s")
busy = max(LINKS, key=lambda l: l[5] * l[6])
print(f"가장 바쁜 연결: {busy[0]} {busy[1]}->{busy[2]} {busy[4]} = {busy[5] * busy[6]:.0f} B/s")
print(f"합계 {sum(amount.values()):.0f} B/s = 초당 약 {sum(amount.values()) / 1024:.1f} KB (무선랜에는 아주 작음)")


def path_ms(ids, robot_ms=200):
    """연결을 차례로 지나는 데 드는 시간 + 로봇이 실제로 서는 데 드는 시간"""
    return sum(LATENCY_MS[BY_ID[i][3]] for i in ids) + robot_ms


print("\n비상 정지(N-02: 0.5초 안) 시간 예산")
for title, ids, extra in [("설계: REST -> WebSocket 밀어주기 -> ROS topic", ["L13", "L6", "L14"], 0),
                          ("로봇이 1초마다 묻는(polling) 설계라면", ["L13", "L14"], 1000)]:
    ms = path_ms(ids) + extra
    print(f"  {title}: {ms} ms  {'통과' if ms <= 500 else '실패'}")

print("\n말 한마디가 할 일이 되기까지(LLM 포함)")
ms = sum(LATENCY_MS[BY_ID[i][3]] for i in ["L2", "L3", "L4", "L5", "L6"])
print(f"  L2 -> L3 -> L4 -> L5 -> L6: 약 {ms / 1000:.1f}초 (대부분 LLM). 기다리는 동안 '알겠어요'를 먼저 말하면 덜 답답함")
