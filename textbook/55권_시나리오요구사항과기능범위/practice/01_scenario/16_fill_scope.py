# 11 실습 16 · 빈칸 채우기: 추적표 빈 곳 찾기와 용량 안에서 범위 고르기
# ____ 여섯 곳을 채운 뒤  py 16_fill_check.py  로 확인합니다.


def steps_without_req(n_steps, reqs):
    """시나리오 단계 번호(1부터) 가운데 어느 요구사항에도 없는 번호 목록"""
    covered = {s for r in reqs for s in r[____]}                # (1) REQS 튜플에서 단계 목록의 자리
    return [i for i in range(1, n_steps + ____) if i not in covered]   # (2) 마지막 단계도 포함


def reqs_without_feature(reqs, features):
    """어느 기능에도 들어 있지 않은 요구사항 ID 목록"""
    used = {rid for f in features for rid in f[-1]}
    return [r[0] for r in reqs if r[0] ____ used]               # (3)


def capacity(people, days, focus, buffer):
    """사람 수 x 작업일 x 집중 비율에서 여유 몫을 뺀 예산(사람-일)"""
    return people * days * focus * (____ - buffer)             # (4)


def choose(features, budget):
    """M은 모두, 그다음 S, C 순서로 같은 등급 안에서는 가치/날이 큰 것부터 예산 안에 넣음"""
    order = {"M": 0, "S": 1, "C": 2}
    ranked = sorted(features, key=lambda f: (order[f[1]], ____ f[2] / f[3]))   # (5) 큰 것부터
    used, inside = 0, []
    for f in ranked:
        if f[1] == "M" or used + f[3] ____ budget:              # (6) 예산을 넘지 않으면
            used += f[3]
            inside.append(f[0])
    return inside, used
