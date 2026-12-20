# 40권 · 9 실습 51 해답: 할 일 API (SQLAlchemy + MariaDB)
import os
from pathlib import Path
from typing import List, Optional

from dotenv import load_dotenv
from fastapi import Depends, FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field
from sqlalchemy import Boolean, Column, Integer, String, create_engine
from sqlalchemy.orm import Session, declarative_base, sessionmaker

# 04_make 또는 answers 아래 어디서든 02_db/fs1_boardback/.env 를 찾음
for up in Path(__file__).resolve().parents:
    if (up / "02_db" / "fs1_boardback" / ".env").exists():
        load_dotenv(up / "02_db" / "fs1_boardback" / ".env")
        break
URL = (f"mysql+pymysql://{os.getenv('DB_USER')}:{os.getenv('DB_PASS')}@{os.getenv('DB_HOST', 'localhost')}"
       f":{os.getenv('DB_PORT', '3306')}/{os.getenv('DB_NAME')}?charset=utf8mb4")
engine = create_engine(URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Todo(Base):
    __tablename__ = "study_py_todo"
    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(30), nullable=False)
    done = Column(Boolean, nullable=False, default=False)


class TodoIn(BaseModel):
    title: str = Field(..., min_length=1, max_length=30)
    done: bool = False


class TodoOut(TodoIn):
    model_config = ConfigDict(from_attributes=True)
    id: int


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def find(db, todo_id):
    item = db.get(Todo, todo_id)
    if item is None:
        raise HTTPException(status_code=404, detail=f"todo {todo_id} not found")
    return item


Base.metadata.create_all(engine)
app = FastAPI(title="할 일 API")


@app.post("/todos", response_model=TodoOut, status_code=201)
def create_todo(data: TodoIn, db: Session = Depends(get_db)):
    item = Todo(**data.model_dump())
    db.add(item)
    db.commit()
    db.refresh(item)
    return item


@app.get("/todos", response_model=List[TodoOut])
def list_todos(done: Optional[bool] = None, db: Session = Depends(get_db)):
    q = db.query(Todo)
    if done is not None:
        q = q.filter(Todo.done == done)
    return q.order_by(Todo.id).all()


@app.get("/todos/{todo_id}", response_model=TodoOut)
def get_todo(todo_id: int, db: Session = Depends(get_db)):
    return find(db, todo_id)


@app.put("/todos/{todo_id}", response_model=TodoOut)
def update_todo(todo_id: int, data: TodoIn, db: Session = Depends(get_db)):
    item = find(db, todo_id)
    item.title, item.done = data.title, data.done
    db.commit()
    db.refresh(item)
    return item


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db: Session = Depends(get_db)):
    db.delete(find(db, todo_id))
    db.commit()
    return {"result": True}
