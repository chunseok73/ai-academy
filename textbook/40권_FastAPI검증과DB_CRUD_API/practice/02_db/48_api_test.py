# 40권 · 9 실습 48 완성한 API를 순서대로 불러 보기 (수업의 호출 테스팅 R1~R5, C, U, D)
import sys
from pathlib import Path
from urllib.parse import unquote

sys.path.insert(0, str(Path(__file__).parent))
from fastapi.testclient import TestClient  # noqa: E402

from fs1_boardback.app.main import app  # noqa: E402


def show(r, label):
    body = r.json()
    if isinstance(body, list):
        body = f"{len(body)}개 {[x['idx'] for x in body][:6]}"
    elif isinstance(body, dict) and "regdate" in body:
        body = {k: v for k, v in body.items() if k != "regdate"}  # 날짜는 실행 시각이라 뺌
    elif r.status_code == 422:
        body = [(".".join(map(str, e["loc"])), e["msg"]) for e in body["detail"]]
    print(f"{label:12} {r.request.method:6} {unquote(str(r.request.url)).replace('http://testserver', ''):34} -> {r.status_code} {body}")


c = TestClient(app)
show(c.get("/reboards"), "R1 전체")
show(c.get("/reboards/3"), "R2 하나")
show(c.get("/reboards/search", params={"name": "이순신"}), "R3 이름")
show(c.get("/reboards/search", params={"subject": "제목1"}), "R4 제목")
show(c.get("/reboards/search", params={"content": "내용2"}), "R5 내용")
show(c.get("/reboards/search"), "조건 없음")
r = c.post("/reboards", json={"name": "홍길동", "subject": "첫 번째 글", "content": "테스트 글입니다."})
show(r, "C 쓰기")
idx = r.json()["idx"]
show(c.put(f"/reboards/{idx}", json={"name": "이순신", "subject": "수정된 제목", "content": "수정된 내용"}), "U 고치기")
show(c.delete(f"/reboards/{idx}"), "D 지우기")
show(c.delete(f"/reboards/{idx}"), "D 다시")
show(c.post("/reboards", json={"name": "가" * 21, "subject": "s", "content": "c"}), "이름 21자")
show(c.get("/reboards/abc"), "번호 아님")
