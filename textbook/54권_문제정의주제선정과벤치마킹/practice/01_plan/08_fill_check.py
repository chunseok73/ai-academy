# 11 실습 8 확인: 채운 파일의 team_mean, weighted_total, workdays를 시험   사용: py 08_fill_check.py [파일]
import importlib.util
import sys
from datetime import date
from pathlib import Path

from plan_data import CRITERIA, HOLIDAYS, SCORES

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("08_fill_plan.py"))
try:
    spec = importlib.util.spec_from_file_location("filled", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except SyntaxError as e:
    sys.exit(f"아직 채우지 않은 빈칸이 있습니다 (SyntaxError, {e.lineno}번째 줄 근처)")

W = [w for _, w in CRITERIA.values()]


def raises(f):
    try:
        f()
    except ValueError:
        return True
    return False


checks = [
    ("team_mean([[1, 2], [3, 4]]) == [2.0, 3.0]", lambda: m.team_mean([[1, 2], [3, 4]]) == [2.0, 3.0]),
    ("물류 팀 평균 총점 4.40", lambda: round(m.weighted_total(m.team_mean(SCORES["물류"]), W), 2) == 4.40),
    ("가중치 합이 1이 아니면 ValueError", lambda: raises(lambda: m.weighted_total([5, 5], [0.5, 0.6]))),
    ("12/16~1/22 일하는 날 26일", lambda: m.workdays(date(2026, 12, 16), date(2027, 1, 22), HOLIDAYS) == 26),
    ("주말만 있는 기간은 0일", lambda: m.workdays(date(2026, 12, 19), date(2026, 12, 20)) == 0),
    ("하루짜리(금요일)는 1일", lambda: m.workdays(date(2027, 1, 22), date(2027, 1, 22)) == 1),
]
ok = 0
for name, f in checks:
    try:
        good = bool(f())
    except Exception as e:  # 계산 중 오류도 틀린 것으로
        good, name = False, f"{name} ({type(e).__name__})"
    ok += good
    print(("통과 " if good else "다시 ") + name)
print(f"{ok}/{len(checks)} 통과")
