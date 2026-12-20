# 40권 · 9 실습 51 확인 스크립트: python 51_make_it_check.py [파일]
import importlib.util
import sys
from pathlib import Path

from fastapi.testclient import TestClient

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("my_todo_api.py"))
if not path.exists():
    print(f"파일이 없습니다: {path.name} (만들고 다시 실행하세요)")
    sys.exit(1)
spec = importlib.util.spec_from_file_location("my_todo_api", path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
for name in ("app", "Base", "engine"):
    if not hasattr(mod, name):
        print("모듈에 이 이름이 필요합니다:", name)
        sys.exit(1)
tables = list(mod.Base.metadata.tables)
if tables != ["study_py_todo"]:  # 다른 표를 지우지 않도록, 연습용 표 하나만 허락
    print("표는 study_py_todo 하나만 만들어야 합니다. 지금:", tables)
    sys.exit(1)
mod.Base.metadata.drop_all(mod.engine)  # 시험 전에 연습용 표를 비우고 새로 만듦
mod.Base.metadata.create_all(mod.engine)
c = TestClient(mod.app)
ok = ng = 0


def check(name, got, want):
    global ok, ng
    if got == want:
        ok += 1
        print("O", name)
    else:
        ng += 1
        print("X", name, f"\n    받은 값: {got}\n    기대 값: {want}")


r = c.post("/todos", json={"title": "React 복습"})
check("POST -> 201", r.status_code, 201)
check("POST 결과", r.json(), {"id": 1, "title": "React 복습", "done": False})
c.post("/todos", json={"title": "FastAPI 복습", "done": True})
check("빈 제목 422", c.post("/todos", json={"title": ""}).status_code, 422)
check("31자 제목 422", c.post("/todos", json={"title": "가" * 31}).status_code, 422)
check("GET 목록", [t["id"] for t in c.get("/todos").json()], [1, 2])
check("GET ?done=true", [t["id"] for t in c.get("/todos", params={"done": "true"}).json()], [2])
check("GET 하나", c.get("/todos/1").json()["title"], "React 복습")
check("GET 없는 번호 404", c.get("/todos/99").status_code, 404)
r = c.put("/todos/1", json={"title": "React 복습", "done": True})
check("PUT done", (r.status_code, r.json().get("done")), (200, True))
check("PUT 없는 번호 404", c.put("/todos/99", json={"title": "x"}).status_code, 404)
check("DELETE", c.delete("/todos/2").json(), {"result": True})
check("DELETE 다시 404", c.delete("/todos/2").status_code, 404)
print(f"성공: {ok}개 모두 통과" if ng == 0 else f"{ng}개를 고치세요 (통과 {ok}개)")
