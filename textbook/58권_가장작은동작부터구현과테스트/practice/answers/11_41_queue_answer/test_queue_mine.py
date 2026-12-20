# 11 실습 41 정답 · TaskQueue 시험 (돌연변이 여섯 개를 모두 잡음)
import unittest

from mvp.task_queue import TaskQueue


class TaskQueueTest(unittest.TestCase):
    def setUp(self):
        self.q = TaskQueue()

    def test_empty_pop_is_none(self):
        self.assertIsNone(self.q.pop())

    def test_first_in_first_out(self):
        for t in (1, 2, 3):
            self.q.push(t)
        self.assertEqual([self.q.pop(), self.q.pop(), self.q.pop()], [1, 2, 3])

    def test_urgent_first(self):
        self.q.push(1, priority=0)
        self.q.push(2, priority=5)
        self.q.push(3, priority=1)
        self.assertEqual([self.q.pop(), self.q.pop(), self.q.pop()], [2, 3, 1])

    def test_duplicate_is_error(self):
        self.q.push(1)
        with self.assertRaises(ValueError):
            self.q.push(1)

    def test_cancel(self):
        self.q.push(1)
        self.q.push(2)
        self.assertTrue(self.q.cancel(1))
        self.assertEqual(len(self.q), 1)
        self.assertEqual(self.q.pop(), 2)

    def test_cancel_missing(self):
        self.assertFalse(self.q.cancel(9))


if __name__ == "__main__":
    unittest.main()
