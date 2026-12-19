# 32권 · RAG 실습 도우미 (31권 rag_lib.py에 올린 파일(name)도 받게 함)
from pathlib import Path

import numpy as np
from openai import OpenAI
from pypdf import PdfReader

DATA = Path(__file__).parent.parent / "data"
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")   # 이 PC의 Ollama
LLM_MODEL = "qwen2.5:7b-instruct-q4_K_M"
EMBED_MODEL = "bge-m3"


def chunking(text, size, overlap):
    """글자 수 size로 자르고, 다음 조각은 overlap만큼 겹쳐 시작 (31권 7 실습 18)"""
    if size <= 0 or not (0 <= overlap < size):
        raise ValueError(f"잘못된 설정: size={size}, overlap={overlap}")
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start : start + size])
        start += size - overlap
    return chunks


def pdf_chunks(src, size=300, overlap=50, name=None, splitter=None):
    """페이지마다 잘라 조각에 출처(파일, 페이지)를 붙인다. src는 경로나 올린 파일"""
    name = name or Path(src).name
    cut = splitter or (lambda t: chunking(t, size, overlap))
    out = []
    for page_num, page in enumerate(PdfReader(src).pages, start=1):
        for c in cut(page.extract_text()):
            if c.strip():
                out.append({"text": c, "metadata": {"source": name, "page": page_num}})
    return out


def embed(texts):
    data = client.embeddings.create(model=EMBED_MODEL, input=texts).data
    vecs = np.array([d.embedding for d in data])
    return vecs / np.linalg.norm(vecs, axis=1, keepdims=True)      # 길이 1 -> 내적 = 코사인 유사도


class MemoryStore:
    def __init__(self, chunks):
        self.chunks = chunks
        self.vecs = embed([c["text"] for c in chunks])

    def search(self, query, k=3, threshold=0.0):
        scores = self.vecs @ embed([query])[0]
        order = np.argsort(scores)[::-1][:k]
        return [(float(scores[i]), self.chunks[i]) for i in order if scores[i] >= threshold]


def chat(messages, model=LLM_MODEL, max_tokens=None):
    r = client.chat.completions.create(model=model, messages=messages, temperature=0, seed=42, max_tokens=max_tokens)
    return r.choices[0].message.content.strip()
