# 40권 · 9 실습 50 확인 스크립트: python 50_fill_check.py [파일]
import importlib.util
import sys
from pathlib import Path

from fastapi.testclient import TestClient

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("50_fill_api.py"))
spec = importlib.util.spec_from_file_location("memo_api", path)
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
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


r = c.get("/memos/1")
check("GET /memos/1 은 200과 장보기", (r.status_code, r.json() and r.json().get("title")), (200, "장보기"))
r = c.get("/memos/99")
check("GET /memos/99 는 404", r.status_code, 404)
r = c.get("/memos/abc")
check("GET /memos/abc 는 422", r.status_code, 422)
r = c.post("/memos", json={"title": "운동", "body": "30분"})
check("POST 는 201", r.status_code, 201)
check("POST 결과의 id", r.json().get("id"), 2)
check("POST 빈 제목은 422", c.post("/memos", json={"title": ""}).status_code, 422)
check("POST 11글자 제목은 422", c.post("/memos", json={"title": "가" * 11}).status_code, 422)
print(f"성공: {ok}개 모두 통과" if ng == 0 else f"{ng}개를 고치세요 (통과 {ok}개)")
