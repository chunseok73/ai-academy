# 11 실습 16 확인: 채운 파일의 네 함수를 시험   사용: py 16_fill_check.py [파일]
import importlib.util
import sys
from pathlib import Path

from scenario_data import FEATURES, REQS, SCENARIO

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("16_fill_scope.py"))
try:
    spec = importlib.util.spec_from_file_location("filled", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except SyntaxError as e:
    sys.exit(f"아직 채우지 않은 빈칸이 있습니다 (SyntaxError, {e.lineno}번째 줄 근처)")

small_reqs = [("R1", "F", "가", [1, 2], ""), ("R2", "F", "나", [], "")]
small_feat = [("a", "M", 5, 4, []), ("b", "S", 2, 1, []), ("c", "S", 4, 4, []), ("d", "C", 5, 2, [])]

checks = [
    ("교재 예시: 요구사항이 없는 단계 없음", lambda: m.steps_without_req(len(SCENARIO), REQS) == []),
    ("작은 예: 3단계 가운데 3번이 빠짐", lambda: m.steps_without_req(3, small_reqs) == [3]),
    ("교재 예시: 기능에 없는 요구사항 N-05", lambda: m.reqs_without_feature(REQS, FEATURES) == ["N-05"]),
    ("5명 x 26일 x 0.6, 여유 15% -> 66.3", lambda: round(m.capacity(5, 26, 0.6, 0.15), 1) == 66.3),
    ("교재 예시 5명: 11개, 65일", lambda: (lambda r: (len(r[0]), r[1]))(m.choose(FEATURES, 66.3)) == (11, 65)),
    ("작은 예 예산 8: a, b 다음 c는 넘쳐서 빼고 C인 d는 들어감",
     lambda: m.choose(small_feat, 8) == (["a", "b", "d"], 7)),
    ("작은 예 예산 3: M은 넘쳐도 넣음", lambda: m.choose(small_feat, 3) == (["a"], 4)),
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
