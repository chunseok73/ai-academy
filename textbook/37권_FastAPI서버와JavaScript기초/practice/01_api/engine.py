# 37권 · 8-7 챗봇 엔진: 매뉴얼 검색(RAG) + Ollama 호출
# 수업 10/13의 pj_local/final(config, rag, features)을 한 파일로 줄인 것. api.py는 이 모듈만 부른다.
import json
import os
import re
import time

import numpy as np
import requests
from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(os.path.dirname(HERE), "data")

# (0) 설정: 36권 8 실습 30처럼 환경 변수가 있으면 그 값을 쓴다
OLLAMA_BASE = os.environ.get("OLLAMA_BASE", "http://127.0.0.1:11434")
LLM_MODEL = os.environ.get("LLM_MODEL", "qwen2.5:7b-instruct-q4_K_M")
EMBED_MODEL = os.environ.get("EMBED_MODEL", "bge-m3")
MODE = os.environ.get("ENGINE_MODE", "real")       # real: Ollama 사용 / mock: 모델 없이 정해진 답(연동 시험용)
MAX_TOKENS = int(os.environ.get("MAX_TOKENS", "300"))
TOP_K = 3
TURNS = 3                                          # 이력은 최근 3턴(6개)까지만
CHUNK_SIZE, OVERLAP = 300, 50
SOURCES = ["sample_manual.pdf"]
DRAWINGS = {                                       # 등록한 도면만 내보낸다: 파일 -> (이름, 찾는 낱말)
    "drawing_TS2000_001.png": ("TS-2000 외형도", ["외형", "구조", "정면", "크기"]),
    "drawing_TS2000_002.png": ("TS-2000 테스트 신호 계통도", ["신호", "계통", "연결"]),
}
DRAWING_INTENT = ["도면", "구조", "보여", "그림"]
SAFETY_WORDS = ["안전", "소켓 교체", "TIB", "끼임", "LOTO", "보호구", "인터록", "감전",
                "전원", "잠금", "비상정지", "ESD", "정전기", "고온", "화상"]
NOT_FOUND = "매뉴얼에서 확인되지 않습니다."
SYSTEM = (
    "당신은 20년 경력의 장비기술팀 베테랑으로, 현장 동료의 질문에 한국어로만 답합니다.\n"
    "규칙\n"
    "1. 아래 [근거] 안에서만 답한다. 근거 밖의 지식은 쓰지 않는다.\n"
    f"2. 근거에 없는 내용을 물으면 '{NOT_FOUND}'라고만 답한다.\n"
    "3. 모든 문장 끝에 그 문장의 근거 번호를 (근거1)처럼 붙인다.\n"
    "4. 답변은 3문장 이내로 짧게 한다."
)


class OllamaError(Exception):
    """모델 서버에 닿지 않음 -> API는 503"""


class SourceNotFoundError(Exception):
    """문서 파일이 없음 -> API는 500"""


def _post(path, body, stream=False, timeout=300):
    try:
        r = requests.post(OLLAMA_BASE + path, json=body, stream=stream, timeout=timeout)
        r.raise_for_status()
        return r
    except requests.RequestException as e:
        raise OllamaError(f"모델 서버에 연결할 수 없습니다: {OLLAMA_BASE}{path}") from e


def _mock_vec(text):
    """연습용 가짜 임베딩: 두 글자 묶음을 256칸에 센다 (모델 없이 비슷한 글끼리 가깝게)"""
    v = np.zeros(256)
    for a, b in zip(text, text[1:]):
        v[(ord(a) * 31 + ord(b)) % 256] += 1
    return v


def embed(texts):
    if MODE == "mock":
        vecs = np.array([_mock_vec(t) for t in texts])
    else:
        data = _post("/v1/embeddings", {"model": EMBED_MODEL, "input": texts}).json()["data"]
        vecs = np.array([d["embedding"] for d in data], dtype=float)
    return vecs / np.maximum(np.linalg.norm(vecs, axis=1, keepdims=True), 1e-12)


class Store:
    def __init__(self, docs, metas, vecs):
        self.docs, self.metas, self.vecs = docs, metas, vecs

    def count(self):
        return len(self.docs)


def open_store():
    """문서를 읽어 조각내고 임베딩해 메모리에 둔다 (수업은 ChromaDB, 35권 참고)"""
    docs, metas = [], []
    for name in SOURCES:
        path = os.path.join(DATA, name)
        if not os.path.isfile(path):
            raise SourceNotFoundError(f"문서가 없습니다: {name}")
        for page_num, page in enumerate(PdfReader(path).pages, start=1):
            text = page.extract_text() or ""
            start = 0
            while start < len(text):
                piece = text[start:start + CHUNK_SIZE].strip()
                if piece:
                    docs.append(piece)
                    metas.append({"source": name, "page": page_num})
                start += CHUNK_SIZE - OVERLAP
    return Store(docs, metas, embed(docs))


def search(store, question, k=TOP_K):
    scores = store.vecs @ embed([question])[0]
    top = np.argsort(-scores)[:k]
    return [store.docs[i] for i in top], [store.metas[i] for i in top]


def build_messages(question, docs, metas, history):
    context = ""
    for i, (chunk, meta) in enumerate(zip(docs, metas), start=1):
        context += f"[근거{i} | {meta['page']}페이지]\n{chunk}\n\n"
    user = f"[매뉴얼 참조]\n{context}[질문]\n{question}"
    return [{"role": "system", "content": SYSTEM}] + history + [{"role": "user", "content": user}]


def _mock_answer(messages):
    question = messages[-1]["content"].split("[질문]\n")[-1]
    page = re.search(r"\[근거1 \| (\d+)페이지\]", messages[-1]["content"]).group(1)
    answer = f"(연습용 답) '{question}'에 가장 가까운 근거는 {page}페이지입니다 (근거1)."
    turns = (len(messages) - 2) // 2
    return answer + (f" (이어서 {turns}턴 받음)" if turns else "")


def ask_llm_stream(messages):
    """답을 조각(토큰 몇 개)으로 차례차례 내놓는다"""
    if MODE == "mock":
        answer = _mock_answer(messages)
        for i in range(0, len(answer), 4):
            time.sleep(0.02)
            yield answer[i:i + 4]
        return
    body = {"model": LLM_MODEL, "messages": messages, "temperature": 0, "seed": 42,
            "max_tokens": MAX_TOKENS, "stream": True}
    r = _post("/v1/chat/completions", body, stream=True)
    r.encoding = "utf-8"
    try:
        for line in r.iter_lines(decode_unicode=True):
            if not line or not line.startswith("data:"):
                continue
            data = line[5:].strip()
            if data == "[DONE]":
                break
            piece = json.loads(data)["choices"][0]["delta"].get("content")
            if piece:
                yield piece
    except requests.RequestException as e:
        raise OllamaError("모델 서버와의 연결이 중간에 끊겼습니다") from e
    finally:
        r.close()                                   # 받는 쪽이 끊으면 모델 스트림도 닫는다


def detect_safety(question, answer):
    return [w for w in SAFETY_WORDS if w in question or w in answer]


def detect_drawings(question, metas):
    if not any(w in question for w in DRAWING_INTENT):
        return []
    if not any(m["source"] == "sample_manual.pdf" for m in metas):
        return []
    hits = [(img, name) for img, (name, words) in DRAWINGS.items() if any(w in question for w in words)]
    return hits or [(img, name) for img, (name, _) in list(DRAWINGS.items())[:1]]


def detect_equipment_code(question):
    m = re.search(r"[A-Z]{2}-\d{4}", question)
    return m.group(0) if m else None


def list_sources():
    return list(SOURCES)


def describe():
    return {"mode": MODE, "model": LLM_MODEL if MODE == "real" else None}
