# 40권 · 9 실습 42 요청 본문을 Pydantic 모델로 검사하기 (수업 10/20 schemas.py)
from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


class ReboardCreate(BaseModel):
    """POST 본문의 계약: 이 모양이 아니면 함수를 부르기 전에 422"""
    name: str = Field(..., min_length=1, max_length=20)  # ... 은 "꼭 있어야 함"
    subject: str = Field(..., max_length=40)
    content: str = Field(..., max_length=50)


app = FastAPI(title="9 실습 42")
BOARD = []


@app.post("/reboards")
def create_reboard(reboard: ReboardCreate):  # 타입이 BaseModel이면 "본문(JSON)에서 읽어라"
    print("   함수가 받은 것:", type(reboard).__name__, reboard.model_dump())
    row = {"idx": len(BOARD) + 1, **reboard.model_dump()}
    BOARD.append(row)
    return row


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
    c = TestClient(app)
    ok = {"name": "홍길동", "subject": "첫 번째 글", "content": "테스트 글입니다."}
    cases = [
        ("(1) 바른 본문", ok),
        ("(2) 이름 21글자", {**ok, "name": "가" * 21}),
        ("(3) 이름 빈 글자", {**ok, "name": ""}),
        ("(4) content 빠짐", {"name": "홍길동", "subject": "제목"}),
        ("(5) subject가 숫자", {**ok, "subject": 123}),
        ("(6) 모르는 칸 hits", {**ok, "hits": 5}),
        ("(7) 본문이 배열", [ok]),
    ]
    for label, body in cases:
        show(c.post("/reboards", json=body), label)
    r = c.post("/reboards", content='{"name": "홍길동",', headers={"Content-Type": "application/json"})
    show(r, "(8) 깨진 JSON")
