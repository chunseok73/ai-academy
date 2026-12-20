# 42권 · 41권과 같음 · 40권 9 실습 48 라우터: 주소와 CRUD 함수 잇기 (수업 10/20 routes.py)
from typing import List, Optional

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from . import crud, database, schemas

router = APIRouter(prefix="/reboards", tags=["Reboard"])


@router.get("/search", response_model=List[schemas.ReboardResponse])  # /{idx}보다 먼저 (9 실습 41)
def search_reboards(name: Optional[str] = None, subject: Optional[str] = None, content: Optional[str] = None,
                    db: Session = Depends(database.get_db)):
    if name:
        return crud.get_by_name(db, name)
    elif subject:
        return crud.get_by_subject(db, subject)
    elif content:
        return crud.get_by_content(db, content)
    raise HTTPException(status_code=400, detail="검색 조건이 없습니다.")


@router.get("/{idx}", response_model=schemas.ReboardResponse)
def get_reboard(idx: int, db: Session = Depends(database.get_db)):
    item = crud.get_reboard(db, idx)
    if not item:
        raise HTTPException(status_code=404, detail=f"Reboard {idx} not found")
    return item


@router.get("", response_model=List[schemas.ReboardResponse])  # /reboards
@router.get("/", response_model=List[schemas.ReboardResponse])  # /reboards/
def get_all_reboards(db: Session = Depends(database.get_db)):
    return crud.get_all_reboards(db)


@router.post("", response_model=schemas.ReboardResponse)
@router.post("/", response_model=schemas.ReboardResponse)
def create_reboard(reboard: schemas.ReboardCreate, db: Session = Depends(database.get_db)):
    return crud.insert_reboard(db, reboard)


@router.put("/{idx}", response_model=schemas.ReboardResponse)
def update_reboard(idx: int, reboard: schemas.ReboardUpdate, db: Session = Depends(database.get_db)):
    updated = crud.update_reboard(db, idx, reboard)
    if not updated:
        raise HTTPException(status_code=404, detail=f"Reboard {idx} not found")
    return updated


@router.delete("/{idx}")
def delete_reboard(idx: int, db: Session = Depends(database.get_db)):
    if not crud.delete_reboard(db, idx):
        raise HTTPException(status_code=404, detail=f"Reboard {idx} not found")
    return {"result": True}
