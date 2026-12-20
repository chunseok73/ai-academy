# 40권 · 9 실습 50 해답: 메모 API
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


class MemoIn(BaseModel):
    title: str = Field(..., min_length=1, max_length=10)  # 빈칸 1
    body: str = ""


app = FastAPI(title="메모 API")
MEMOS = {1: {"id": 1, "title": "장보기", "body": "우유"}}


@app.get("/memos")
def list_memos():
    return list(MEMOS.values())


@app.get("/memos/{memo_id}")
def get_memo(memo_id: int):  # 빈칸 2
    if memo_id not in MEMOS:
        raise HTTPException(status_code=404, detail=f"memo {memo_id} not found")  # 빈칸 3
    return MEMOS[memo_id]


@app.post("/memos", status_code=201)  # 빈칸 4
def create_memo(memo: MemoIn):
    new_id = max(MEMOS) + 1
    MEMOS[new_id] = {"id": new_id, **memo.model_dump()}
    return MEMOS[new_id]
