# 40권 · 9 실습 41 경로 매개변수와 쿼리 매개변수 (수업 10/20 fs1_boardback routes.py)
# DB 없이 리스트에 글 5개를 두고, 주소의 어느 부분이 함수의 어느 인자로 들어가는지 본다
from typing import Optional

from fastapi import FastAPI, HTTPException, Query
from fastapi.testclient import TestClient

BOARD = [
    {"idx": 1, "name": "홍길동", "subject": "제목1", "content": "내용1"},
    {"idx": 2, "name": "이순신", "subject": "제목2", "content": "내용2"},
    {"idx": 3, "name": "강감찬", "subject": "제목3", "content": "내용3"},
    {"idx": 4, "name": "이순신", "subject": "두 번째 글", "content": "내용4"},
    {"idx": 5, "name": "유관순", "subject": "제목5", "content": "내용5"},
]
app = FastAPI(title="9 실습 41")


@app.get("/reboards")
def list_reboards(limit: int = Query(10, ge=1, le=50), desc: bool = True):
    """쿼리 매개변수: ?limit=2&desc=false (안 주면 기본값)"""
    rows = sorted(BOARD, key=lambda r: r["idx"], reverse=desc)
    return rows[:limit]


@app.get("/reboards/search")  # /reboards/{idx} 보다 먼저 등록한다
def search_reboards(name: Optional[str] = None, subject: Optional[str] = None):
    if name:
        return [r for r in BOARD if r["name"] == name]  # 이름은 정확히 같은 것
    if subject:
        return [r for r in BOARD if subject in r["subject"]]  # 제목은 일부만 같아도
    raise HTTPException(status_code=400, detail="검색 조건이 없습니다.")


@app.get("/reboards/{idx}")
def get_reboard(idx: int):
    """경로 매개변수: /reboards/3 의 3이 int로 바뀌어 idx에 들어감"""
    for r in BOARD:
        if r["idx"] == idx:
            return r
    raise HTTPException(status_code=404, detail=f"Reboard {idx} not found")


# 같은 함수들을 순서만 거꾸로 등록한 앱
wrong = FastAPI()
wrong.get("/reboards/{idx}")(get_reboard)
wrong.get("/reboards/search")(search_reboards)


def show(r, label=None):
    """응답 한 줄 요약: 목록은 번호만, 422는 (위치, 메시지)만"""
    try:
        body = r.json()
    except ValueError:
        body = r.text or "(본문 없음)"
    if isinstance(body, list):
        body = [x.get("idx", x.get("id")) for x in body]
    elif r.status_code == 422 and isinstance(body, dict):
        body = [(".".join(map(str, e["loc"])), e["msg"]) for e in body["detail"]]
    print(f"{label or r.request.method + ' ' + str(r.request.url).replace('http://testserver', '')} -> {r.status_code} {body}")


if __name__ == "__main__":
    c = TestClient(app)  # 서버를 켜지 않고 앱에 바로 요청을 보내는 시험용 클라이언트
    for url in ["/reboards", "/reboards?limit=2", "/reboards?desc=false&limit=3", "/reboards?limit=0",
                "/reboards/3", "/reboards/abc", "/reboards/99",
                "/reboards/search?name=이순신", "/reboards/search?subject=제목", "/reboards/search"]:
        show(c.get(url), "GET " + url)
    print("\n순서를 거꾸로 등록한 앱")
    show(TestClient(wrong).get("/reboards/search?name=이순신"), "GET /reboards/search?name=이순신")
