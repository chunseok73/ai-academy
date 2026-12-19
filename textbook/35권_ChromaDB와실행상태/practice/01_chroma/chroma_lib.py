# 35권 · ChromaDB 로컬 RAG 도우미 (수업 10/12 t06~t09의 공통 부분을 함수로)
from pathlib import Path

import chromadb
import requests
from chromadb.config import Settings
from pypdf import PdfReader

HERE = Path(__file__).parent
DATA = HERE.parent / "data"
STORE_DIR = HERE / "store" / "chroma_db"            # 수업 '_store/chroma_db'
OLLAMA = "http://localhost:11434"
EMBED_MODEL = "bge-m3"
LLM_MODEL = "qwen2.5:7b-instruct-q4_K_M"
CHUNK_SIZE, OVERLAP, TOP_K = 300, 50, 3


def page_chunks(pdf_path):
    """페이지마다 CHUNK_SIZE 글자씩 자르고, 조각마다 출신 페이지를 기억 (수업 t06의 (1))"""
    chunks, pages = [], []
    for page_num, page in enumerate(PdfReader(pdf_path).pages, start=1):
        ptext, start = page.extract_text(), 0
        while start < len(ptext):
            piece = ptext[start:start + CHUNK_SIZE].strip()
            if piece:                                    # 빈 조각은 버림
                chunks.append(piece)
                pages.append(page_num)
            start += CHUNK_SIZE - OVERLAP
    return chunks, pages


def embed(texts):
    """bge-m3로 글 목록을 벡터 목록으로 (수업과 같이 requests로)"""
    data = {"model": EMBED_MODEL, "input": texts}
    result = requests.post(f"{OLLAMA}/v1/embeddings", json=data, timeout=300).json()["data"]
    return [d["embedding"] for d in result]


def open_collection(name="manual"):
    """디스크의 ChromaDB를 열고 컬렉션을 가져옴 (없으면 만듦)"""
    client = chromadb.PersistentClient(path=str(STORE_DIR),
                                       settings=Settings(anonymized_telemetry=False))   # 사용 통계 보내지 않음
    col = client.get_or_create_collection(name, metadata={"hnsw:space": "cosine"},     # 코사인 거리
                                          embedding_function=None)   # 임베딩은 우리가 직접 (기본 모델 내려받기 안 함)
    return client, col


def ask(messages):
    data = {"model": LLM_MODEL, "messages": messages, "temperature": 0, "seed": 42}
    r = requests.post(f"{OLLAMA}/v1/chat/completions", json=data, timeout=300).json()
    return r["choices"][0]["message"]["content"].strip()
