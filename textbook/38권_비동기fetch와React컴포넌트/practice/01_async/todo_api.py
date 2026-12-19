# 38권 · 연습용 할 일·글 API (수업 10/16의 jsonplaceholder.typicode.com과 같은 모양을 이 PC 안에서)
# 실행: python -m uvicorn todo_api:app --port 8000
import os

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="연습용 할 일 API")
if os.environ.get("API_CORS") == "1":               # 다른 출처의 브라우저 페이지가 부르도록 허락 (9 실습 16)
    app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
                       allow_methods=["*"], allow_headers=["*"])

TODOS = [
    {"userId": 1, "id": 1, "title": "37권 복습하기", "completed": False},
    {"userId": 1, "id": 2, "title": "Node.js 설치 확인", "completed": True},
    {"userId": 2, "id": 3, "title": "fetch로 JSON 받기", "completed": False},
]
POSTS = []


class PostIn(BaseModel):
    title: str
    userId: int
    body: str = ""


@app.get("/todos")
def todos(completed: bool | None = None):
    return [t for t in TODOS if completed is None or t["completed"] == completed]


@app.get("/todos/{todo_id}")
def todo(todo_id: int):
    for t in TODOS:
        if t["id"] == todo_id:
            return t
    raise HTTPException(status_code=404, detail="그런 할 일이 없습니다")


@app.post("/posts", status_code=201)                # 201 Created: 새로 만들었음
def add_post(post: PostIn):
    new = {"id": 101 + len(POSTS), **post.model_dump()}
    POSTS.append(new)
    return new
