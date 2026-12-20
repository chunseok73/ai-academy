# 11 실습 8 · 빈칸 채우기: 기획에 쓰는 계산 세 가지(팀 평균, 가중 총점, 일하는 날)
# ____ 여섯 곳을 채운 뒤  py 08_fill_check.py  로 확인합니다.
from datetime import timedelta


def team_mean(rows):
    """팀원 점수 표(행: 사람, 열: 기준) -> 기준별 평균 목록"""
    return [sum(col) / ____ for col in zip(*rows)]              # (1) 사람 수로 나눔


def weighted_total(scores, weights):
    """기준별 점수와 가중치 -> 총점. 가중치를 더하면 1이어야 함"""
    if abs(sum(weights) - ____) > 1e-9:                         # (2)
        raise ValueError("가중치의 합이 1이 아님")
    return sum(s * w for s, w in ____(scores, weights))         # (3) 두 목록을 짝지음


def workdays(start, end, holidays=()):
    """start~end(둘 다 포함)에서 토·일과 공휴일을 뺀 날 수"""
    count, d = 0, start
    while d ____ end:                                           # (4) end 날도 포함
        if d.weekday() < ____ and d not in holidays:            # (5) 월 0 ... 금 4, 토 5
            count += 1
        d += timedelta(days=____)                               # (6)
    return count
