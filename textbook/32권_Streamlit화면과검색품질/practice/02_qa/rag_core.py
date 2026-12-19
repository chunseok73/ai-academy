# 32권 · 7-6 사내 규정 Q&A의 RAG 부분 (수업 10/07 rag/app.py를 이 PC의 Ollama로)
from pathlib import Path

import numpy as np
import pandas as pd
from openai import OpenAI

APP_DIR = Path(__file__).parent
ORIGIN_CSV = APP_DIR.parent / "data" / "company_manual01.csv"    # 원본
EMB_DIR = APP_DIR / "embedding"
CACHE_DOCS = EMB_DIR / "em01.csv"                                 # 캐시 복사본
CACHE_EMB = EMB_DIR / "em01.npy"                                  # 임베딩 결과
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
EMBED_MODEL = "bge-m3"
LLM_MODEL = "qwen2.5:7b-instruct-q4_K_M"
NOT_FOUND = "규정에 명시되어 있지 않습니다."


def get_embedding(texts):
    data = client.embeddings.create(model=EMBED_MODEL, input=texts).data
    return np.array([d.embedding for d in data], dtype=np.float32)


def cosine_similarity_matrix(emb_matrix, q_vec):
    """emb_matrix: (N, D), q_vec: (D,) -> (N,)"""
    q_norm = np.linalg.norm(q_vec) + 1e-12
    e_norm = np.linalg.norm(emb_matrix, axis=1) + 1e-12
    return (emb_matrix @ q_vec) / (e_norm * q_norm)


def build_index():
    """원본 CSV를 읽어 임베딩하고 캐시 파일 두 개로 저장"""
    df = pd.read_csv(ORIGIN_CSV)
    emb = get_embedding(df["content"].astype(str).tolist())
    EMB_DIR.mkdir(exist_ok=True)
    df.to_csv(CACHE_DOCS, index=False)
    np.save(CACHE_EMB, emb)
    return df, emb


def load_or_create_index():
    """캐시가 있으면 읽고, 없으면 처음 한 번 만든다. (표, 벡터, "cache" 또는 "new")"""
    if CACHE_DOCS.exists() and CACHE_EMB.exists():
        df, emb = pd.read_csv(CACHE_DOCS), np.load(CACHE_EMB)
        if emb.shape[0] != len(df):
            raise ValueError("em01.npy 행 수와 em01.csv 문서 수가 다릅니다.")
        return df, emb, "cache"
    df, emb = build_index()
    return df, emb, "new"


def search_manual(docs_df, doc_emb, question, top_k=3):
    sims = cosine_similarity_matrix(doc_emb, get_embedding([question])[0])
    result = docs_df.copy()
    result["similarity"] = sims
    return result.sort_values("similarity", ascending=False).head(top_k)


def ask_llm(question, snippets):
    context = "\n".join(f"- {s}" for s in snippets)
    prompt = f"""당신은 회사 규정을 잘 아는 인사/총무 담당자입니다.
아래 [회사 규정] 근거만 사용해 간결하고 명확하게 답변하세요.
근거에 없는 내용이면 "{NOT_FOUND}"라고 답하세요.
[회사 규정]
{context}
[질문]
{question}
[답변 형식]
- 결론: (한 문장)
- 근거: (규정 문장 인용/요약 1~2개)"""
    r = client.chat.completions.create(model=LLM_MODEL, messages=[{"role": "user", "content": prompt}],
                                       temperature=0, seed=42)
    return r.choices[0].message.content.strip()
