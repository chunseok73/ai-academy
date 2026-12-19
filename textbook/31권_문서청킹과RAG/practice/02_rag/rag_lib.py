# 31권 · 7-5 RAG 실습 도우미: PDF 조각 만들기, 임베딩, 검색, LLM 호출
from pathlib import Path

import numpy as np
from openai import OpenAI
from pypdf import PdfReader

DATA = Path(__file__).parent.parent / "data"
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")   # 이 PC의 Ollama
LLM_MODEL = "qwen2.5:7b-instruct-q4_K_M"
EMBED_MODEL = "bge-m3"


def chunking(text, size, overlap):
    """글자 수 size로 자르고, 다음 조각은 overlap만큼 겹쳐 시작 (수업 t05)"""
    if size <= 0 or not (0 <= overlap < size):
        raise ValueError(f"잘못된 설정: size={size}, overlap={overlap}")
    chunks, start = [], 0
    while start < len(text):
        chunks.append(text[start : start + size])
        start += size - overlap
    return chunks


def pdf_chunks(path, size=300, overlap=50):
    """페이지마다 잘라 조각에 출처(파일, 페이지)를 붙인다"""
    out = []
    for page_num, page in enumerate(PdfReader(path).pages, start=1):
        for c in chunking(page.extract_text(), size, overlap):
            out.append({"text": c, "metadata": {"source": Path(path).name, "page": page_num}})
    return out


def embed(texts):
    data = client.embeddings.create(model=EMBED_MODEL, input=texts).data
    vecs = np.array([d.embedding for d in data])
    return vecs / np.linalg.norm(vecs, axis=1, keepdims=True)      # 길이 1 -> 내적 = 코사인 유사도


class MemoryStore:
    def __init__(self, chunks):
        self.chunks = chunks
        self.vecs = embed([c["text"] for c in chunks])               # 한 번에 임베딩

    def search(self, query, k=3, threshold=0.0):
        scores = self.vecs @ embed([query])[0]
        order = np.argsort(scores)[::-1][:k]
        return [(float(scores[i]), self.chunks[i]) for i in order if scores[i] >= threshold]


def chat(messages):
    r = client.chat.completions.create(model=LLM_MODEL, messages=messages, temperature=0, seed=42)
    return r.choices[0].message.content.strip()


def rag_messages(question, results):
    """검색 결과를 문맥으로 붙인 프롬프트 (수업 t12 rag_service의 프롬프트)"""
    context = "\n\n".join(f"- {c['text']}" for _, c in results)
    prompt = f"""당신은 검색 문서 기반으로 답변하는 RAG 전문가입니다.
[관련 문서들]
{context}
[사용자 질문]
{question}
위 문서를 근거로 정확하고 친절한 한국어 답변을 생성하세요."""
    return [{"role": "system", "content": "당신은 문서 기반 RAG QA 전문가입니다."},
            {"role": "user", "content": prompt}]
