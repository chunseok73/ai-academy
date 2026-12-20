# 42권 · 9 실습 63 AI 기능 주소: 글 번호만 받고, 요약할 글과 프롬프트는 서버가 정한다
import threading

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel
from sqlalchemy.orm import Session

from . import ai_engine, crud, database

router = APIRouter(prefix="/ai", tags=["AI"])


class SummaryOut(BaseModel):
    idx: int
    summary: str
    model: str
    elapsed_ms: int
    cached: bool = False


_cache = {}  # (번호, 제목, 내용, 모드) -> 요약. 글이 바뀌면 열쇠가 달라져 다시 요약
_lock = threading.Lock()  # 여러 요청이 동시에 와도 사전을 안전하게 (수업 api.py의 _col_lock과 같은 생각)


@router.post("/summary/{idx}", response_model=SummaryOut)
def summary(idx: int, db: Session = Depends(database.get_db)):
    row = crud.get_reboard(db, idx)
    if not row:
        raise HTTPException(status_code=404, detail=f"Reboard {idx} not found")
    key = (idx, row.subject, row.content, ai_engine.settings()["mode"])
    with _lock:
        if key in _cache:
            return {**_cache[key], "cached": True}
    try:
        result = ai_engine.summarize(row.subject, row.content)  # 오래 걸리는 일은 잠금 밖에서
    except ai_engine.AIError as e:
        raise HTTPException(status_code=503, detail=str(e))  # 503: 지금은 서비스할 수 없음
    out = {"idx": idx, **result}
    with _lock:
        _cache[key] = out
    return out
