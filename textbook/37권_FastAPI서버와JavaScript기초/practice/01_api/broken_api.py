# 37권 · 8 실습 42 일부러 계약을 어긴 API (연동 시험이 무엇을 잡는지 보려고)
import json
import os
import time

from fastapi import FastAPI
from fastapi.responses import FileResponse, StreamingResponse

import engine

app = FastAPI(title="계약을 어긴 API")
DOCS = [("sample_manual.pdf", 4, "챔버 온도는 125도를 넘으면 안 된다")]


@app.get("/health")
def health():
    return {"ok": True, "stream": True, "feedback": False}


@app.post("/chat")
def chat(req: dict):                                   # (1) 모양 검사 없음: 무엇이든 받는다
    q = req.get("question", "")
    return {"answer": f"{q}에 대한 답입니다.", "log_id": None,
            "sources": [f"{s} {p}페이지" for s, p, _ in DOCS],   # (2) 객체가 아니라 글자
            "drawings": [{"name": "외형도", "path": os.path.join(engine.DATA, "drawing_TS2000_001.png")}],  # (3) 서버 경로
            "safety": []}


@app.post("/feedback")
def feedback(req: dict):
    return {"ok": True}


@app.get("/drawings/{name}")
def drawing(name: str):                                # (4) 폴더를 통째로 열어 둠
    return FileResponse(os.path.join(engine.DATA, name))


@app.post("/chat/stream")
def chat_stream(req: dict):
    def body():
        for t in ["답", "입니다"]:                       # (5) 근거보다 토큰이 먼저, done 없음
            yield f"event: token\ndata: {json.dumps({'t': t}, ensure_ascii=False)}\n\n"
            time.sleep(0.05)
        yield f"event: sources\ndata: {json.dumps([])}\n\n"
    return StreamingResponse(body(), media_type="text/event-stream")
