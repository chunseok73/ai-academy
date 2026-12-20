# 42권 · 9 실습 67 빈칸 채우기: 글 제목 다듬기 AI 주소
# "____" 네 곳을 고치세요. 확인: python 67_fill_check.py  (pj_fullstack 폴더에서, 서버를 켜지 않아도 됨)
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from fs1_boardback.app import ai_engine, crud, database

router = APIRouter(prefix="/ai", tags=["AI"])


@router.post("/title/{idx}")
def better_title(idx: int, db: Session = Depends(database.get_db)):
    row = crud.get_reboard(db, ____)  # 빈칸 1: 글 하나 꺼내기
    if not row:
        raise HTTPException(status_code=____, detail="없는 글")  # 빈칸 2: 없는 글
    try:
        result = ai_engine.summarize(row.subject, row.content)
    except ____ as e:  # 빈칸 3: AI 엔진이 던지는 오류
        raise HTTPException(status_code=____, detail=str(e))  # 빈칸 4: 지금은 서비스할 수 없음
    return {"idx": idx, "title": result["summary"][:40]}
