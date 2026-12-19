# 33권 · RAG 실습 도우미 (32권 rag_lib.py와 같음)
from pathlib import Path

import numpy as np
from openai import OpenAI
from pypdf import PdfReader

DATA = Path(__file__).parent.parent / "data"
TS_PDF = DATA / "sample_manual.pdf"          # TS-2000 파이널 테스트 (후공정)
WP_PDF = DATA / "wp3000_manual.pdf"          # WP-3000 웨이퍼 프로브 (전공정)
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")   # 이 PC의 Ollama
LLM_MODEL = "qwen2.5:7b-instruct-q4_K_M"
EMBED_MODEL = "bge-m3"


def chunking(text, size, overlap):
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start : start + size])
        start += size - overlap
    return chunks


def pdf_chunks(path, size=300, overlap=50):
    """페이지마다 잘라 조각에 출처(파일 이름, 페이지)를 붙인다"""
    out = []
    for page_num, page in enumerate(PdfReader(path).pages, start=1):
        for c in chunking(page.extract_text(), size, overlap):
            if c.strip():
                out.append({"text": c, "metadata": {"source": Path(path).name, "page": page_num}})
    return out


def embed(texts):
    data = client.embeddings.create(model=EMBED_MODEL, input=texts).data
    vecs = np.array([d.embedding for d in data])
    return vecs / np.linalg.norm(vecs, axis=1, keepdims=True)


class MemoryStore:
    def __init__(self, chunks, vecs=None):
        self.chunks = chunks
        self.vecs = embed([c["text"] for c in chunks]) if vecs is None else vecs

    def search(self, query, k=3, threshold=0.0):
        scores = self.vecs @ embed([query])[0]
        order = np.argsort(scores)[::-1][:k]
        return [(float(scores[i]), self.chunks[i]) for i in order if scores[i] >= threshold]


def chat(messages, max_tokens=None):
    r = client.chat.completions.create(model=LLM_MODEL, messages=messages, temperature=0, seed=42, max_tokens=max_tokens)
    return r.choices[0].message.content.strip()


def context_of(results):
    """검색 결과를 [근거N | 파일 N페이지] 형식의 글로"""
    return "".join(f"[근거{i} | {c['metadata']['source']} {c['metadata']['page']}페이지]\n{c['text']}\n\n"
                   for i, (_, c) in enumerate(results, start=1))
