# 40권 · 9 실습 43 응답 모델과 상태 코드 (수업 10/20 schemas.py의 ReboardResponse, routes.py)
from datetime import datetime

from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


class ReboardIn(BaseModel):
    name: str = Field(..., max_length=20)
    subject: str = Field(..., max_length=40)
    content: str = Field(..., max_length=50)


class ReboardOut(ReboardIn):  # 내보낼 칸: 받은 칸 + 번호, 날짜
    idx: int
    regdate: datetime


# 저장된 줄에는 밖에 보이면 안 되는 칸(password, ip)도 있다
BOARD = {1: {"idx": 1, "name": "홍길동", "subject": "제목1", "content": "내용1",
             "regdate": datetime(2026, 10, 20, 14, 30), "password": "1234", "ip": "192.168.0.7"}}
app = FastAPI(title="9 실습 43")


def find(idx):
    if idx not in BOARD:
        raise HTTPException(status_code=404, detail=f"Reboard {idx} not found")
    return BOARD[idx]


@app.get("/raw/{idx}")  # response_model 없음: 돌려준 dict가 그대로 나감
def get_raw(idx: int):
    return find(idx)


@app.get("/reboards/{idx}", response_model=ReboardOut)  # ReboardOut의 칸만 골라 나감
def get_reboard(idx: int):
    return find(idx)


@app.post("/reboards", response_model=ReboardOut, status_code=201)  # 새로 만들면 201 Created
def create_reboard(item: ReboardIn):
    idx = max(BOARD) + 1
    BOARD[idx] = {"idx": idx, **item.model_dump(), "regdate": datetime(2026, 10, 20, 15, 0),
                  "password": "0000", "ip": "127.0.0.1"}
    return BOARD[idx]


@app.put("/reboards/{idx}", response_model=ReboardOut)
def update_reboard(idx: int, item: ReboardIn):
    row = find(idx)
    row.update(item.model_dump())  # 날짜, 비밀번호는 그대로
    return row


@app.delete("/reboards/{idx}", status_code=204)  # 204 No Content: 본문 없이 성공
def delete_reboard(idx: int):
    find(idx)
    del BOARD[idx]


@app.get("/broken", response_model=ReboardOut)  # 약속한 칸을 빠뜨린 응답
def broken():
    return {"idx": 9, "name": "칸이 모자람"}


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
    c = TestClient(app, raise_server_exceptions=False)  # 서버 오류도 500 응답으로 받아 보기
    show(c.get("/raw/1"))
    show(c.get("/reboards/1"))
    new = {"name": "이순신", "subject": "새 글", "content": "내용"}
    show(c.post("/reboards", json=new))
    show(c.put("/reboards/2", json={**new, "subject": "고친 제목"}))
    show(c.put("/reboards/9", json=new))
    r = c.delete("/reboards/2")
    show(r)
    print("   204의 본문 길이:", len(r.content))
    show(c.get("/reboards/2"))
    show(c.get("/broken"))
