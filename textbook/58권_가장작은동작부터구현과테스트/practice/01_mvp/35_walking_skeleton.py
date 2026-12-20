# 11 실습 35 · 걷는 뼈대(v0) 돌려 보기: 말 한마디 -> 작업 한 건 -> 상태 하나가 끝까지 바뀌는가
# 진짜는 api와 checker뿐이고, planner, store, robot은 가짜입니다. 서버 없이 TestClient로 부릅니다.
from fastapi.testclient import TestClient

from mvp.app import create_app
from mvp.robot_sim import FakeRobot

robot = FakeRobot(pick_success=1.0)
client = TestClient(create_app(robot=robot))


def call(method, url, body=None):
    r = client.request(method, url, json=body)
    d = r.json()
    if isinstance(d, dict) and "status" in d:
        short = f"작업 {d['id']} {d['status']}" + (f" {d['seconds']}초" if d.get("seconds") else "")
    elif isinstance(d, dict) and "detail" in d:
        short = d["detail"] if isinstance(d["detail"], str) else "; ".join(map(str, d["detail"]))[:70]
    else:
        short = str(d)
    print(f"{method:4} {url:15} {str(body or ''):32} -> {r.status_code} {short}")
    return r


call("POST", "/commands", {"text": "물 하나 가져와"})
call("POST", "/robot/run-next")
call("GET", "/tasks/1")
print("   로봇 기록:", " / ".join(robot.log))
call("POST", "/commands", {"text": "라면 가져와"})
call("POST", "/commands", {"text": "춤춰 봐"})
call("POST", "/robot/run-next")
call("POST", "/robot/run-next")
print("   (춤춰 봐 -> '할 수 없어요'라고 말하는 작업: 55권 11 실습 13의 새 요구사항)")
call("POST", "/estop")
call("POST", "/commands", {"text": "휴지 가져와"})

print("\n집기가 가끔 실패하는 로봇(성공 확률 0.7)으로 열 번")
robot2 = FakeRobot(pick_success=0.7, seed=3)
c2 = TestClient(create_app(robot=robot2))
results = []
for _ in range(10):
    c2.post("/commands", json={"text": "물 가져와"})
    results.append(c2.post("/robot/run-next").json()["status"])
print("  ", " ".join(results), f"-> 성공 {results.count('완료')}/10 (N-04: 8번 이상)")

print("\n같은 로봇으로 '열 번 시험'을 200번 되풀이하면")
passed = 0
for k in range(200):
    r = FakeRobot(pick_success=0.7, seed=100 + k)
    ok = sum(r.run([{"action": "pick", "target": "빨강"}])[0] for _ in range(10))
    passed += ok >= 8
print(f"   열 번 가운데 8번 이상 성공한 경우 {passed}/200 -> 한 번의 시험 통과는 운일 수 있음")
