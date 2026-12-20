# 41권 · 40권 9 실습 48 FastAPI 앱의 시작점 (수업 10/20 main.py)
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from . import routes
from .database import Base, engine

Base.metadata.create_all(bind=engine)  # 모델의 표가 없으면 만듦 (있으면 그대로)

app = FastAPI(title="FastAPI Reboard API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 연습용: 어느 출처의 페이지든 허락 (실제 서비스는 출처를 적음)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes.router)
