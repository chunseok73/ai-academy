# 35권 · 8 실습 22 빈칸 완성: WP-3000 문서에서만 찾고 유사도로 출력하기
# Ollama 없이 실행되도록 3차원짜리 연습 벡터를 씁니다. DB는 메모리에만 만듭니다(EphemeralClient).
import chromadb
from chromadb.config import Settings

client = chromadb.EphemeralClient(settings=Settings(anonymized_telemetry=False))
col = client.get_or_create_collection("fill_demo", metadata={"hnsw:space": "cosine"}, embedding_function=None)
col.add(ids=["t1", "t2", "w1", "w2"],
        embeddings=[[0.9, 0.1, 0.0], [0.2, 0.9, 0.1], [0.8, 0.2, 0.1], [0.1, 0.1, 0.9]],
        documents=["TS-2000 소켓 접촉 저항", "TS-2000 챔버 온도", "WP-3000 니들 침압", "WP-3000 척 온도"],
        metadatas=[{"source": "ts2000"}, {"source": "ts2000"}, {"source": "wp3000"}, {"source": "wp3000"}])

q_vec = [1.0, 0.1, 0.0]                                      # "접촉 압력" 같은 질문의 벡터라고 가정
r = col.query(query_embeddings=[q_vec], n_results=2,
              include=["documents", "distances"])            # 빈칸 1: where로 source가 wp3000인 것만
for doc, dist in zip(r["documents"][0], r["distances"][0]):
    score = dist                                             # 빈칸 2: 코사인 거리 -> 유사도
    print(f"{score:.3f}  {doc}")
