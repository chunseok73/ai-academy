# 11 실습 37 · 시험이 먼저: 수업 12/03의 상자 좌표 문제를 '고치기 전 코드'와 '고친 코드'에 같은 시험으로 돌려 보기
import unittest

import mvp.vision
from tests import test_vision


def before(box, w, h):
    """수업 12/03 고치기 전: 항상 비율이라고 보고 곱함"""
    return [int(box[0] * w), int(box[1] * h), int(box[2] * w), int(box[3] * h)]


def run_tests(func, title):
    mvp.vision.to_pixels = func
    test_vision.to_pixels = func              # 시험 파일이 가져간 이름도 바꿔 끼움
    suite = unittest.defaultTestLoader.loadTestsFromModule(test_vision)
    result = unittest.TestResult()
    suite.run(result)
    bad = [t.id().split(".")[-1] for t, _ in result.failures + result.errors]
    print(f"{title}: {result.testsRun}개 가운데 실패 {len(bad)}개 {bad}")
    return bad


after = mvp.vision.to_pixels
run_tests(before, "고치기 전")
run_tests(after, "고친 뒤 ")
print("\n고치기 전 코드가 픽셀 상자 [100, 50, 300, 200]을 받으면:", before([100, 50, 300, 200], 640, 480))
print("-> 화면 밖 아주 먼 곳을 가리켜, 로봇이 물체를 못 찾고 멈춘 것과 같은 일이 생김")
