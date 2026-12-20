# 11 실습 36 · 저장소와 API 시험: 가짜를 꽂아 끝에서 끝까지 (unittest)
import unittest

from fastapi.testclient import TestClient

from mvp.app import create_app
from mvp.robot_sim import FakeRobot
from mvp.store import TaskStore


class StoreTest(unittest.TestCase):
    def setUp(self):                      # 시험마다 새 메모리 DB: 앞 시험의 데이터가 섞이지 않음
        self.store = TaskStore()

    def test_add_then_waiting(self):
        tid = self.store.add("물 가져와", [])
        self.assertEqual(self.store.get(tid)["status"], "대기")
        self.assertEqual(self.store.next_waiting(), tid)

    def test_bad_status(self):
        tid = self.store.add("물 가져와", [])
        with self.assertRaises(ValueError):
            self.store.set_status(tid, "끝남")

    def test_missing_task(self):
        with self.assertRaises(KeyError):
            self.store.get(99)


class ApiTest(unittest.TestCase):
    def setUp(self):
        self.robot = FakeRobot(pick_success=1.0)
        self.client = TestClient(create_app(robot=self.robot))

    def test_command_to_done(self):
        r = self.client.post("/commands", json={"text": "물 가져와"})
        self.assertEqual(r.status_code, 201)
        r = self.client.post("/robot/run-next")
        self.assertEqual(r.json()["status"], "완료")
        self.assertLessEqual(r.json()["seconds"], 120)          # N-03: 2분 안

    def test_bad_plan_is_422(self):
        app = create_app(planner=lambda text: [{"action": "fly", "target": "하늘"}])
        r = TestClient(app).post("/commands", json={"text": "날아"})
        self.assertEqual(r.status_code, 422)

    def test_estop_blocks_new_commands(self):
        self.client.post("/estop")
        r = self.client.post("/commands", json={"text": "물 가져와"})
        self.assertEqual(r.status_code, 409)

    def test_no_waiting_task(self):
        self.assertEqual(self.client.post("/robot/run-next").status_code, 404)

    def test_failed_pick_is_saved(self):
        client = TestClient(create_app(robot=FakeRobot(pick_success=0.0)))
        client.post("/commands", json={"text": "라면 가져와"})
        self.assertEqual(client.post("/robot/run-next").json()["status"], "실패")


if __name__ == "__main__":
    unittest.main()
