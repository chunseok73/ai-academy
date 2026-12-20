# 40권 · 9 실습 50 빈칸 채우기: 메모 API (경로, 본문 검증, 상태 코드)
# "빈칸" 표시가 있는 네 곳만 고쳐서 50_fill_check.py가 모두 O가 되게 만듭니다.
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


class MemoIn(BaseModel):
    title: str = Field(..., max_length=10)  # 빈칸 1: 빈 제목("")도 통과함 -> 한 글자 이상
    body: str = ""


app = FastAPI(title="메모 API")
MEMOS = {1: {"id": 1, "title": "장보기", "body": "우유"}}


@app.get("/memos")
def list_memos():
    return list(MEMOS.values())


@app.get("/memos/{memo_id}")
def get_memo(memo_id: str):  # 빈칸 2: 번호가 글자로 들어와 MEMOS에서 못 찾음
    if memo_id not in MEMOS:
        return None  # 빈칸 3: 없으면 404 오류여야 함
    return MEMOS[memo_id]


@app.post("/memos")  # 빈칸 4: 새로 만들었으면 201 Created
def create_memo(memo: MemoIn):
    new_id = max(MEMOS) + 1
    MEMOS[new_id] = {"id": new_id, **memo.model_dump()}
    return MEMOS[new_id]
