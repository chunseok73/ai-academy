# 42권 · 9 실습 67 해답
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from fs1_boardback.app import ai_engine, crud, database

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/title/{idx}")
def better_title(idx: int, db: Session = Depends(database.get_db)):
    row = crud.get_reboard(db, idx)  # 빈칸 1: 글 하나 꺼내기
    if not row:
        raise HTTPException(status_code=404, detail="없는 글")  # 빈칸 2: 없는 글
    try:
        result = ai_engine.summarize(row.subject, row.content)
    except ai_engine.AIError as e:  # 빈칸 3: AI 엔진이 던지는 오류
        raise HTTPException(status_code=503, detail=str(e))  # 빈칸 4: 지금은 서비스할 수 없음
    return {"idx": idx, "title": result["summary"][:40]}
