# 11 실습 36 · 계획 검사기 시험 (unittest)
import unittest

from mvp.checker import check_plan
from mvp.planner import fake_plan


def step(action, target):
    return {"action": action, "target": target}


class CheckPlanTest(unittest.TestCase):
    def test_fake_plan_for_water_passes(self):
        self.assertEqual(check_plan(fake_plan("물 가져와")), [])

    def test_empty_plan(self):
        self.assertEqual(check_plan([]), ["계획이 비어 있음"])

    def test_unknown_action(self):
        self.assertIn("1단계: 모르는 동작 dance", check_plan([step("dance", "?")]))

    def test_unknown_place(self):
        self.assertIn("1단계: 모르는 장소 선반 D", check_plan([step("move", "선반 D")]))

    def test_place_without_pick(self):
        self.assertIn("1단계: 들고 있지 않은데 놓음", check_plan([step("place", "상자")]))

    def test_still_holding_at_end(self):
        self.assertEqual(check_plan([step("pick", "빨강")]), ["끝날 때 아직 들고 있음"])

    def test_too_many_steps(self):
        self.assertEqual(check_plan([step("say", "안녕")] * 9), ["단계가 8개보다 많음"])


if __name__ == "__main__":
    unittest.main()
