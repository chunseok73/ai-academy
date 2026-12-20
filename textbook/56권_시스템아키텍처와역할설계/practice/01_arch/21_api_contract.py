# 11 실습 21 · API 약속(계약)을 FastAPI 뼈대로 적고, 시나리오 순서대로 불러 보기
# 서버를 띄우지 않고 TestClient로 같은 파이썬 안에서 부릅니다(네트워크 없음).
# LLM 자리에는 정해진 답을 주는 가짜 planner를 꽂았습니다. 진짜는 llm_lib.ask_llm으로 바꿉니다.
from typing import Literal

from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field

app = FastAPI(title="물류 관제 API 뼈대")


class CommandIn(BaseModel):
    text: str = Field(min_length=1, max_length=100)


class Step(BaseModel):
    action: Literal["move", "pick", "place", "say"]          # F-03: 네 동작만
    target: str


class Task(BaseModel):
    id: int
    text: str
    steps: list[Step]
    status: Literal["대기", "진행", "완료", "실패"] = "대기"     # F-05: 네 상태


class StatusIn(BaseModel):
    status: Literal["진행", "완료", "실패"]
    seconds: float | None = None


TASKS: dict[int, Task] = {}
ORDERS = [{"id": 1, "item": "물", "at": "09:10"}, {"id": 2, "item": "라면", "at": "09:12"}]
STATE = {"estop": False}
SHELF = {"물": ("선반 A", "빨강"), "라면": ("선반 B", "초록"), "휴지": ("선반 C", "파랑")}


def fake_planner(text):
    """LLM 대신: '물 하나 가져와' -> move, pick, move, place"""
    for item, (shelf, color) in SHELF.items():
        if item in text:
            return [{"action": "move", "target": shelf}, {"action": "pick", "target": color},
                    {"action": "move", "target": "포장대"}, {"action": "place", "target": "상자"}]
    return [{"action": "dance", "target": "?"}]               # 할 수 없는 일 -> 검사에서 걸려야 함


@app.get("/orders")
def orders():
    return sorted(ORDERS, key=lambda o: o["at"])              # F-01: 주문 시각 순


@app.post("/commands", status_code=201)
def command(cmd: CommandIn) -> Task:
    if STATE["estop"]:
        raise HTTPException(409, "비상 정지 중")
    try:
        steps = [Step(**s) for s in fake_planner(cmd.text)]  # F-04: 검사를 통과한 것만
    except ValueError:
        raise HTTPException(422, "할 수 없는 계획")
    task = Task(id=len(TASKS) + 1, text=cmd.text, steps=steps)
    TASKS[task.id] = task
    return task


@app.patch("/tasks/{task_id}")
def set_status(task_id: int, body: StatusIn) -> Task:
    if task_id not in TASKS:
        raise HTTPException(404, "없는 작업")
    TASKS[task_id].status = body.status
    return TASKS[task_id]


@app.post("/estop")
def estop():
    STATE["estop"] = True                                     # 실제로는 여기서 WebSocket(L6)으로 bridge에 보냄
    return {"estop": True}


client = TestClient(app)
CALLS = [
    ("GET", "/orders", None),
    ("POST", "/commands", {"text": "물 하나 가져와"}),
    ("PATCH", "/tasks/1", {"status": "진행"}),
    ("PATCH", "/tasks/1", {"status": "완료", "seconds": 84.5}),
    ("POST", "/commands", {"text": "춤춰 봐"}),
    ("POST", "/commands", {"text": ""}),
    ("PATCH", "/tasks/9", {"status": "완료"}),
    ("PATCH", "/tasks/1", {"status": "끝남"}),
    ("POST", "/estop", None),
    ("POST", "/commands", {"text": "라면 가져와"}),
]
for method, url, body in CALLS:
    r = client.request(method, url, json=body)
    data = r.json()
    if isinstance(data, dict) and "steps" in data:
        short = f"작업 {data['id']} {data['status']} " + ", ".join(f"{s['action']}:{s['target']}" for s in data["steps"])
    elif isinstance(data, dict) and "detail" in data:
        d = data["detail"]
        short = d if isinstance(d, str) else f"입력 검사 실패: {d[0]['loc'][-1]}"
    else:
        short = str(data)
    print(f"{method:5} {url:10} {str(body or ''):40} -> {r.status_code} {short}")

paths = sorted({(m.upper(), r.path) for r in app.routes if hasattr(r, "methods") for m in r.methods if r.path.startswith("/") and not r.path.startswith(("/docs", "/openapi", "/redoc"))})
print("\n이 API의 약속:", ", ".join(f"{m} {p}" for m, p in paths))
