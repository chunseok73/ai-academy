# 37권 · 8-7 챗봇 API (수업 10/13 pj_fast/final/api.py를 이 교재의 engine.py에 맞춘 것)
# 실행: python -m uvicorn api:app --port 8000
#       ENGINE_MODE=mock 이면 모델 없이 정해진 답 (연동 시험용)
import json
import os
import threading
import time
from typing import Literal

import anyio
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, StreamingResponse
from pydantic import BaseModel, field_validator
from starlette.concurrency import run_in_threadpool

import engine

app = FastAPI(title="매뉴얼 챗봇 API", version="study")

if os.environ.get("API_CORS") == "1":               # 브라우저 페이지가 다른 출처에서 직접 부를 때만 (9-2)
    app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])


# 1. 요청의 모양 (계약). 모양이 다르면 FastAPI가 422로 거절한다
class Message(BaseModel):
    role: Literal["user", "assistant"]   # system은 받지 않는다. 프롬프트는 서버가 정한다
    content: str


class User(BaseModel):                   # 보낼 거면 네 가지를 모두, 아니면 null
    id: str
    name: str
    dept: str
    level: int


class ChatReq(BaseModel):
    question: str
    history: list[Message] = []
    user: User | None = None

    @field_validator("question")
    @classmethod
    def _not_blank(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("질문이 비어 있습니다")
        return v


class FeedbackReq(BaseModel):
    log_id: int
    value: Literal["good", "bad"]


# 2. 창고(검색용 조각과 벡터)는 처음 한 번만 연다 (Streamlit의 @st.cache_resource와 같은 뜻)
_store = None
_lock = threading.Lock()


def store():
    global _store
    if _store is None:
        with _lock:
            if _store is None:
                _store = engine.open_store()
    return _store


def to_sources(docs, metas):
    return [{"source": m["source"], "page": m["page"], "preview": d.replace("\n", " ")[:45] + "..."}
            for d, m in zip(docs, metas)]


def to_drawings(pairs):
    return [{"name": name, "url": f"/drawings/{img}"} for img, name in pairs]


# 3. 한 턴: (이벤트 이름, 내용)을 차례로 내놓는다. 먼저 정해지는 것(근거, 도면)을 먼저 보낸다
def run_chat(req: ChatReq):
    t0 = time.time()
    yield "status", {"phase": "retrieving"}
    try:
        docs, metas = engine.search(store(), req.question)
    except engine.OllamaError as e:
        yield "error", {"code": "MODEL_DOWN", "detail": str(e)}
        return
    except engine.SourceNotFoundError as e:
        yield "error", {"code": "STORE_ERROR", "detail": str(e)}
        return
    yield "sources", to_sources(docs, metas)
    yield "drawings", to_drawings(engine.detect_drawings(req.question, metas))
    yield "status", {"phase": "generating"}

    history = [m.model_dump() for m in req.history][-(engine.TURNS * 2):]   # 서버도 상한을 다시 건다
    messages = engine.build_messages(req.question, docs, metas, history)
    parts = []
    try:
        for piece in engine.ask_llm_stream(messages):
            parts.append(piece)
            yield "token", {"t": piece}
    except engine.OllamaError as e:
        yield "error", {"code": "MODEL_DOWN", "detail": str(e)}
        return
    answer = "".join(parts)
    yield "safety", engine.detect_safety(req.question, answer)
    yield "done", {"log_id": None, "equipment_code": engine.detect_equipment_code(req.question),
                   "elapsed_ms": int((time.time() - t0) * 1000)}


# 4. 같은 run_chat()을 두 가지 모양으로 내보낸다
def sse(event, data):
    """SSE 한 건: event 줄 + data 줄 + 빈 줄. 빈 줄을 빠뜨리면 받는 쪽에 아무것도 안 온다"""
    return f"event: {event}\ndata: {json.dumps(data, ensure_ascii=False)}\n\n"


@app.post("/chat/stream")
async def chat_stream(req: ChatReq):
    gen = run_chat(req)
    end = object()

    async def body():
        try:
            while True:
                item = await run_in_threadpool(next, gen, end)    # 모델 기다리는 동안 서버가 멈추지 않게
                if item is end:
                    break
                yield sse(*item)
        finally:
            with anyio.CancelScope(shield=True):
                await run_in_threadpool(gen.close)                # 받는 쪽이 끊으면 모델 호출도 닫음

    return StreamingResponse(body(), media_type="text/event-stream",
                             headers={"Cache-Control": "no-cache, no-transform", "X-Accel-Buffering": "no"})


@app.post("/chat")
def chat(req: ChatReq):
    """스트리밍이 막히는 환경을 위한 길: 같은 run_chat()을 끝까지 모아서 한 번에 돌려준다"""
    out = {"answer": "", "log_id": None, "sources": [], "drawings": [], "safety": [], "equipment_code": None}
    for name, data in run_chat(req):
        if name == "token":
            out["answer"] += data["t"]
        elif name in ("sources", "drawings", "safety"):
            out[name] = data
        elif name == "done":
            out["log_id"] = data["log_id"]
            out["equipment_code"] = data["equipment_code"]
        elif name == "error":
            raise HTTPException(status_code=503 if data["code"] == "MODEL_DOWN" else 500, detail=data["detail"])
    return out


@app.get("/health")
def health():
    """'살아 있는가'가 아니라 '받을 준비가 됐는가'. 첫 호출은 창고를 여느라 느리다"""
    try:
        n = store().count()
    except (engine.OllamaError, engine.SourceNotFoundError) as e:
        raise HTTPException(status_code=503, detail=str(e))
    return {"ok": True, "stream": True, "logging": False, "feedback": False, "chunks": n,
            "documents": engine.list_sources(), **engine.describe()}


@app.post("/feedback")
def feedback(req: FeedbackReq):
    raise HTTPException(status_code=501, detail="로그 저장을 사용하지 않아 피드백 기록을 지원하지 않습니다.")


@app.get("/drawings/{name}")
def drawing(name: str):
    """폴더를 통째로 열지 않는다: 등록한 도면 이름만 내보내고 나머지는 404"""
    if name not in engine.DRAWINGS:
        raise HTTPException(status_code=404, detail="등록되지 않은 도면입니다")
    return FileResponse(os.path.join(engine.DATA, name), media_type="image/png")
