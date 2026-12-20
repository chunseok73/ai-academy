# 11 실습 8 해답: 빈칸 여섯 곳을 채운 team_mean, weighted_total, workdays
# 확인: 01_plan 폴더에서  py 08_fill_check.py ..\answers\11_08_fill_answer.py
from datetime import timedelta


def team_mean(rows):
    """팀원 점수 표(행: 사람, 열: 기준) -> 기준별 평균 목록"""
    return [sum(col) / len(col) for col in zip(*rows)]              # (1) 사람 수로 나눔


def weighted_total(scores, weights):
    """기준별 점수와 가중치 -> 총점. 가중치를 더하면 1이어야 함"""
    if abs(sum(weights) - 1) > 1e-9:                         # (2)
        raise ValueError("가중치의 합이 1이 아님")
    return sum(s * w for s, w in zip(scores, weights))         # (3) 두 목록을 짝지음


def workdays(start, end, holidays=()):
    """start~end(둘 다 포함)에서 토·일과 공휴일을 뺀 날 수"""
    count, d = 0, start
    while d <= end:                                           # (4) end 날도 포함
        if d.weekday() < 5 and d not in holidays:            # (5) 월 0 ... 금 4, 토 5
            count += 1
        d += timedelta(days=1)                               # (6)
    return count
