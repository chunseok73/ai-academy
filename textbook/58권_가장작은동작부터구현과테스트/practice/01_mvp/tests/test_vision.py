# 11 실습 37 · 상자 좌표 변환 시험: 고치기 전에 먼저 '틀린 경우'를 시험으로 적음
import unittest

from mvp.vision import to_pixels

W, H = 640, 480


class ToPixelsTest(unittest.TestCase):
    def test_ratio_box(self):                 # 로컬 VLM(Qwen)처럼 0~1 비율로 답함
        self.assertEqual(to_pixels([0.1, 0.2, 0.5, 0.6], W, H), [64, 96, 320, 288])

    def test_pixel_box(self):                 # 픽셀로 답하는 모델
        self.assertEqual(to_pixels([100, 50, 300, 200], W, H), [100, 50, 300, 200])

    def test_whole_screen(self):
        self.assertEqual(to_pixels([0, 0, 1, 1], W, H), [0, 0, 640, 480])

    def test_outside_is_clipped(self):        # 화면 밖으로 나간 값
        self.assertEqual(to_pixels([600, 400, 700, 520], W, H), [600, 400, 640, 480])

    def test_swapped_corners(self):           # 오른쪽 아래를 먼저 적은 경우
        self.assertEqual(to_pixels([300, 200, 100, 50], W, H), [100, 50, 300, 200])

    def test_wrong_length(self):
        with self.assertRaises(ValueError):
            to_pixels([1, 2, 3], W, H)


if __name__ == "__main__":
    unittest.main()
