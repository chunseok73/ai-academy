# 42권 · 9 실습 62 FastAPI 앱의 시작점 (41권 main.py + AI 라우터 + /health)
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import text

from . import ai_engine, ai_routes, routes
from .database import Base, SessionLocal, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(title="FastAPI Reboard API + AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # 연습용: 어느 출처의 페이지든 허락 (실제 서비스는 출처를 적음)
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes.router)  # /reboards ... (40권)
app.include_router(ai_routes.router)  # /ai ... (이번 권)


@app.get("/health")
def health():
    """받을 준비가 됐는지: DB와 AI를 따로 확인 (수업 pj_fast의 /health처럼 readiness)"""
    try:
        with SessionLocal() as db:
            db.execute(text("SELECT 1"))
        db_state = "ok"
    except Exception as e:  # DB가 꺼지면 게시판 전체를 쓸 수 없음
        raise HTTPException(status_code=503, detail=f"DB 연결 실패: {type(e).__name__}")
    ai = ai_engine.status()
    # AI가 안 돼도 게시판은 쓸 수 있으므로 200, 대신 ai.ready로 알려 줌
    return {"ok": True, "db": db_state, "ai": ai}
