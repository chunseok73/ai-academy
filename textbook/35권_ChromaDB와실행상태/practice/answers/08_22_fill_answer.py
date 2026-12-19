# 35권 · 8 실습 22 해답: WP-3000 문서에서만 찾고 유사도로 출력하기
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
              where={"source": "wp3000"},                    # 빈칸 1: WP-3000 문서만
              include=["documents", "distances"])
for doc, dist in zip(r["documents"][0], r["distances"][0]):
    score = 1 - dist                                         # 빈칸 2: 유사도 = 1 - 거리
    print(f"{score:.3f}  {doc}")
