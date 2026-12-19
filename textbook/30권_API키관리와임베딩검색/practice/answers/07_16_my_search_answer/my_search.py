# 30권 · 7 실습 16 해답 예: 코사인 유사도로 찾는 벡터 검색 함수
import math


def cosine(v1, v2):
    dot = sum(x * y for x, y in zip(v1, v2))
    return dot / (math.sqrt(sum(x * x for x in v1)) * math.sqrt(sum(y * y for y in v2)))


def search(query_vec, docs, k=3, filter=None, threshold=0.0):
    scored = []
    for d in docs:
        meta = d["metadata"]
        if filter and any(meta.get(key) != val for key, val in filter.items()):
            continue
        score = cosine(query_vec, d["embedding"])
        if score >= threshold:
            scored.append((score, d["text"]))
    scored.sort(key=lambda t: t[0], reverse=True)
    return scored[:k]
