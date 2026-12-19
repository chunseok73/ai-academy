# 37권 · 8 실습 36 가장 작은 FastAPI 서버 (수업 10/13 pj_fast의 api.py를 줄인 것)
# 실행: python -m uvicorn hello_api:app --port 8000   (이 폴더에서)
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="첫 API")


class AddReq(BaseModel):          # 요청 본문(JSON)의 모양: a와 b는 정수
    a: int
    b: int


@app.get("/hello")                # GET /hello?name=홍길동
def hello(name: str = "학습자"):
    return {"message": f"안녕하세요, {name}님"}       # dict를 돌려주면 JSON 응답이 됨


@app.post("/add")                 # POST /add  본문 {"a": 3, "b": 4}
def add(req: AddReq):
    return {"a": req.a, "b": req.b, "sum": req.a + req.b}


@app.get("/health")
def health():
    return {"ok": True}
