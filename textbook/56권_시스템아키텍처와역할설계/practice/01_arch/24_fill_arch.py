# 11 실습 24 · 빈칸 채우기: 주고받기 찾기, 흐르는 양, 시간 예산
# ____ 여섯 곳을 채운 뒤  py 24_fill_check.py  로 확인합니다.


def find_handoffs(steps):
    """steps: [(누가, 무엇을), ...] -> 누가 바뀌는 곳 [(단계 번호, 앞사람, 뒷사람), ...] (단계 번호는 앞 단계, 1부터)"""
    out = []
    for i in range(len(steps) - ____):                          # (1) 마지막 단계는 뒤가 없음
        a, b = steps[i][0], steps[i + 1][0]
        if a ____ b:                                            # (2)
            out.append((i + 1, a, b))
    return out


def bytes_per_sec(links):
    """links: (ID, 보내는 쪽, 받는 쪽, 방식, 내용, 크기, 초당 횟수) -> 초당 모두 몇 byte"""
    return sum(l[5] ____ l[6] for l in links)                   # (3)


def path_ms(ids, links, latency, robot_ms=200):
    """연결 ID를 차례로 지날 때 걸리는 ms (방식별 latency 합) + 로봇이 서는 시간"""
    by_id = {l[0]: l for l in links}
    return sum(latency[by_id[i][____]] for i in ids) + robot_ms   # (4) 방식은 몇 번째 자리?


def uncovered(handoff_steps, handoff_links, links):
    """연결이 하나도 없거나, 없는 연결 ID를 적은 주고받기 단계 목록"""
    ids = {l[0] for l in links}
    return [s for s in handoff_steps
            if not handoff_links.get(s) or ____(i not in ids for i in handoff_links[s])]   # (5) 하나라도


def busiest(links):
    """초당 byte가 가장 큰 연결의 ID"""
    return ____(links, key=lambda l: l[5] * l[6])[0]            # (6)
