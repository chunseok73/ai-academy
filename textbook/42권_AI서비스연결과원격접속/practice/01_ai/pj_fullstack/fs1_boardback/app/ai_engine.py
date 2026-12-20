# 42권 · 9 실습 62 AI 엔진: 서버 안에서 AI를 부르는 일만 맡는 모듈 (수업 10/13 pj_fast의 _engine, rag와 같은 자리)
# 라우터(ai_routes.py)는 "무엇을 요약할지"만 정하고, "어떻게 모델을 부르는지"는 여기에만 둔다.
import os
import time

import requests

MODEL = "qwen2.5:7b-instruct-q4_K_M"
SYSTEM = ("당신은 게시판 글을 요약하는 도우미입니다. "
          "제목과 내용을 읽고 한국어 한 문장(40자 이내)으로만 요약하세요. 다른 말은 붙이지 마세요.")


class AIError(Exception):
    """AI를 부르지 못했을 때 (모델 꺼짐, 시간 초과 등). 라우터가 503으로 바꾼다."""


def settings():
    """설정은 부를 때마다 환경 변수에서 읽는다 (서버를 켤 때 정한 값, 시험할 때 바꾸기 쉬움)"""
    return {"mode": os.getenv("AI_MODE", "real"),
            "base": os.getenv("OLLAMA_BASE", "http://localhost:11434"),
            "timeout": float(os.getenv("AI_TIMEOUT", "120"))}


def summarize(subject: str, content: str) -> dict:
    s = settings()
    t0 = time.time()
    if s["mode"] == "mock":  # 모델 없이: 화면, 시험, 수업 시연용 (항상 같은 답)
        text = f"[연습용 요약] {subject} - {content[:15]}"
        return {"summary": text, "model": "mock", "elapsed_ms": int((time.time() - t0) * 1000)}
    data = {"model": MODEL, "temperature": 0, "seed": 42, "max_tokens": 80,
            "messages": [{"role": "system", "content": SYSTEM},  # 프롬프트는 서버가 정한다
                         {"role": "user", "content": f"[제목]\n{subject}\n\n[내용]\n{content}"}]}
    try:
        r = requests.post(s["base"] + "/v1/chat/completions", json=data, timeout=s["timeout"])
        r.raise_for_status()
    except requests.Timeout:
        raise AIError(f"MODEL_TIMEOUT: {s['timeout']}초 안에 답이 없습니다")
    except requests.ConnectionError:
        raise AIError(f"MODEL_DOWN: {s['base']} 에 연결할 수 없습니다")
    except requests.HTTPError as e:
        raise AIError(f"MODEL_ERROR: {e.response.status_code} {e.response.text[:80]}")
    text = r.json()["choices"][0]["message"]["content"].strip()
    return {"summary": text, "model": MODEL, "elapsed_ms": int((time.time() - t0) * 1000)}


def status() -> dict:
    """받을 준비가 됐는지 (readiness): 모델 서버가 켜져 있고 쓸 모델이 있는지"""
    s = settings()
    if s["mode"] == "mock":
        return {"mode": "mock", "ready": True}
    try:
        tags = requests.get(s["base"] + "/api/tags", timeout=3).json()
    except requests.RequestException:
        return {"mode": "real", "ready": False, "reason": f"{s['base']} 에 연결할 수 없음"}
    names = [m["name"] for m in tags.get("models", [])]
    if MODEL not in names:
        return {"mode": "real", "ready": False, "reason": f"{MODEL} 모델이 없음"}
    return {"mode": "real", "ready": True, "model": MODEL}
