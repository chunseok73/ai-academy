# 42권 · 41권과 같음 · 40권 9 실습 47 CRUD 함수: 세션으로 표를 읽고 쓰기 (수업 10/20 crud.py)
from sqlalchemy import desc
from sqlalchemy.orm import Session

from . import models, schemas


def insert_reboard(db: Session, reboard: schemas.ReboardCreate):
    db_item = models.Reboard(**reboard.model_dump())  # 객체 만들기 (아직 DB에 없음)
    db.add(db_item)  # 세션에 넣기
    db.commit()  # INSERT 실행하고 확정
    db.refresh(db_item)  # DB가 정한 idx, regdate를 다시 읽어 옴
    return db_item


def update_reboard(db: Session, idx: int, reboard: schemas.ReboardUpdate):
    db_item = db.query(models.Reboard).filter(models.Reboard.idx == idx).first()
    if not db_item:
        return None
    for key, value in reboard.model_dump().items():
        setattr(db_item, key, value)  # db_item.name = value ... (바뀐 칸을 세션이 기억)
    db.commit()  # UPDATE 실행
    db.refresh(db_item)
    return db_item


def delete_reboard(db: Session, idx: int):
    db_item = db.query(models.Reboard).filter(models.Reboard.idx == idx).first()
    if not db_item:
        return False
    db.delete(db_item)
    db.commit()  # DELETE 실행
    return True


def get_reboard(db: Session, idx: int):
    return db.query(models.Reboard).filter(models.Reboard.idx == idx).first()  # 없으면 None


def get_all_reboards(db: Session):
    return db.query(models.Reboard).order_by(desc(models.Reboard.idx)).all()


def get_by_name(db: Session, name: str):  # 이름은 정확히 일치
    return db.query(models.Reboard).filter(models.Reboard.name == name).order_by(desc(models.Reboard.idx)).all()


def get_by_subject(db: Session, subject: str):  # 제목, 내용은 부분 일치 (like '%...%')
    return (db.query(models.Reboard).filter(models.Reboard.subject.like(f"%{subject}%"))
            .order_by(desc(models.Reboard.idx)).all())


def get_by_content(db: Session, content: str):
    return (db.query(models.Reboard).filter(models.Reboard.content.like(f"%{content}%"))
            .order_by(desc(models.Reboard.idx)).all())
