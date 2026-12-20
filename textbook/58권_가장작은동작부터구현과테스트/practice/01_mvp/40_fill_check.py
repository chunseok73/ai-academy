# 11 실습 40 확인: 채운 check_plan에 11 실습 36의 검사기 시험(tests/test_checker.py)과 몇 가지를 더 돌림
#   사용: py 40_fill_check.py [파일]
import importlib.util
import sys
import unittest
from pathlib import Path

from tests import test_checker

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("40_fill_checker.py"))
try:
    spec = importlib.util.spec_from_file_location("filled", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except SyntaxError as e:
    sys.exit(f"아직 채우지 않은 빈칸이 있습니다 (SyntaxError, {e.lineno}번째 줄 근처)")

test_checker.check_plan = m.check_plan                 # 시험이 부르는 함수를 채운 것으로 바꿔 끼움


class MoreTest(unittest.TestCase):
    def test_pick_place_pick_place(self):
        s = [{"action": "pick", "target": "빨강"}, {"action": "place", "target": "상자"}] * 2
        self.assertEqual(m.check_plan(s), [])

    def test_double_pick(self):
        s = [{"action": "pick", "target": "빨강"}, {"action": "pick", "target": "초록"},
             {"action": "place", "target": "상자"}]
        self.assertEqual(m.check_plan(s), ["2단계: 이미 들고 있는데 또 집음"])

    def test_eight_steps_ok(self):
        self.assertEqual(m.check_plan([{"action": "say", "target": "안녕"}] * 8), [])

    def test_not_list(self):
        self.assertEqual(m.check_plan("move 선반 A"), ["계획이 비어 있음"])


def flatten(suite):
    """묶음(TestSuite) 안의 시험을 하나씩 꺼냄"""
    for x in suite:
        if isinstance(x, unittest.TestCase):
            yield x
        else:
            yield from flatten(x)


loader = unittest.defaultTestLoader
tests = list(flatten(loader.loadTestsFromModule(test_checker))) + list(flatten(loader.loadTestsFromTestCase(MoreTest)))
ok = 0
for t in tests:
    result = unittest.TestResult()
    t.run(result)
    good = result.wasSuccessful()
    ok += good
    print(("통과 " if good else "다시 ") + t.id().split(".")[-1])
print(f"{ok}/{len(tests)} 통과")
