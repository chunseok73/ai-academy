# 30권 · 7 실습 13 메모리 벡터 저장소: 저장, 검색, 메타데이터 필터, 점수 기준
import math

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
EMBED_MODEL = "bge-m3"          # 이 PC의 Ollama에 있는 임베딩 모델 (수업 10/08)

from sample_docs import sample_documents


def embed(text):
    return client.embeddings.create(model=EMBED_MODEL, input=[text]).data[0].embedding


def cosine(v1, v2):
    dot = sum(x * y for x, y in zip(v1, v2))
    return dot / (math.sqrt(sum(x * x for x in v1)) * math.sqrt(sum(y * y for y in v2)))


class MemoryVectorStore:
    def __init__(self):
        self.rows = []                                  # (text, embedding, metadata)

    def add_documents(self, docs):
        for d in docs:
            self.rows.append((d["text"], embed(d["text"]), d["metadata"]))

    def similarity_search(self, query, k=5, filter=None, threshold=0.0):
        q = embed(query)
        scored = []
        for text, vec, meta in self.rows:
            if filter and any(meta.get(key) != val for key, val in filter.items()):
                continue                               # 메타데이터가 다르면 건너뜀
            score = cosine(q, vec)
            if score >= threshold:
                scored.append((score, text, meta))
        scored.sort(key=lambda t: t[0], reverse=True)  # 점수 내림차순
        return scored[:k]


store = MemoryVectorStore()
store.add_documents(sample_documents)
print("저장한 문서:", len(store.rows), "/ 벡터 차원:", len(store.rows[0][1]))


def show(title, results):
    print(title)
    for score, text, meta in results:
        print(f"  {score:.3f} | {text[:24]}... | {meta}")


show("(1) search1 '외계에서 온 답장' k=2", store.similarity_search("외계에서 온 답장", k=2))
show("(2) search2 같은 질문 + filter(author=john)",
     store.similarity_search("외계에서 온 답장", filter={"author": "john", "article_type": "blog"}))
show("(3) '미래의 나에게서 온 경고' 점수 0.5 이상만", store.similarity_search("미래의 나에게서 온 경고", threshold=0.5))
show("(4) '김치찌개 끓이는 법' k=1", store.similarity_search("김치찌개 끓이는 법", k=1))
show("(5) '김치찌개 끓이는 법' 점수 0.5 이상만", store.similarity_search("김치찌개 끓이는 법", threshold=0.5))
print("  (결과 없음)" if not store.similarity_search("김치찌개 끓이는 법", threshold=0.5) else "")
