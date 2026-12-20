# 59권 · 재현 확인용 데모: 서버 없이 '물 가져와' 한 건을 처음부터 끝까지 돌리고 결과 한 줄을 찍음
#   사용: py run_demo.py            (가짜 planner, 네트워크 없음)
from fastapi.testclient import TestClient

from mvp.app import create_app

client = TestClient(create_app())
task = client.post("/commands", json={"text": "물 가져와"}).json()
done = client.post("/robot/run-next").json()
print(f"작업 {done['id']} {task['status']} -> {done['status']}, {done['seconds']}초, 단계 {len(done['steps'])}개")
