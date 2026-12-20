# 42권 · 41권과 같음 · 40권 9 실습 46 DB 연결 관리 (수업 10/20 fs1_boardback/app/database.py)
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv(Path(__file__).resolve().parent.parent / ".env")  # fs1_boardback/.env (수업은 load_dotenv()만)

DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "3306")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = f"mysql+pymysql://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}?charset=utf8mb4"

engine = create_engine(DATABASE_URL, pool_pre_ping=True)  # 연결을 모아 두고(pool) 다시 씀
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)  # 세션(작업 단위)을 만드는 틀
Base = declarative_base()  # 모델 클래스들의 부모


def get_db():
    """요청마다 세션을 하나 열어 주고, 응답이 끝나면 닫는다 (9 실습 44의 get_store와 같은 모양)"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
