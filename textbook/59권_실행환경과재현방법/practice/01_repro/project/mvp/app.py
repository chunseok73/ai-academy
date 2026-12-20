# 59권(58권에서 가져옴) · 걷는 뼈대 API: 명령 -> 계획 -> 검사 -> 저장 -> (로봇이 가져가 실행) -> 상태
# create_app에 planner, store, robot을 넘겨 받으므로 시험 때 가짜를 꽂을 수 있음(의존성 주입)
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .checker import check_plan
from .planner import fake_plan
from .robot_sim import FakeRobot
from .store import TaskStore


class CommandIn(BaseModel):
    text: str = Field(min_length=1, max_length=100)


def create_app(planner=fake_plan, store=None, robot=None):
    app = FastAPI(title="물류 로봇 걷는 뼈대")
    app.state.store = store or TaskStore()
    app.state.robot = robot or FakeRobot()

    @app.post("/commands", status_code=201)
    def command(cmd: CommandIn):
        if app.state.robot.stopped:
            raise HTTPException(409, "비상 정지 중")
        steps = planner(cmd.text)
        problems = check_plan(steps)
        if problems:
            raise HTTPException(422, problems)
        task_id = app.state.store.add(cmd.text, steps)
        return app.state.store.get(task_id)

    @app.post("/robot/run-next")
    def run_next():
        """다리 노드 대신: 대기 중인 작업 하나를 로봇에 보내고 결과를 저장"""
        task_id = app.state.store.next_waiting()
        if task_id is None:
            raise HTTPException(404, "대기 중인 작업 없음")
        store = app.state.store
        store.set_status(task_id, "진행")
        ok, sec = app.state.robot.run(store.get(task_id)["steps"])
        store.set_status(task_id, "완료" if ok else "실패", sec)
        return store.get(task_id)

    @app.get("/tasks/{task_id}")
    def get_task(task_id: int):
        try:
            return app.state.store.get(task_id)
        except KeyError:
            raise HTTPException(404, "없는 작업")

    @app.post("/estop")
    def estop():
        app.state.robot.estop()
        return {"estop": True}

    return app
