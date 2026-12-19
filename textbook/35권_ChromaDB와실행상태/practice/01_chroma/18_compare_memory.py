# 35권 · 8 실습 18 31~33권의 메모리 창고(numpy)와 ChromaDB는 같은 답을 찾나
import time

import numpy as np

from chroma_lib import TOP_K, embed, open_collection

client, col = open_collection()
everything = col.get(include=["embeddings", "documents"])          # DB의 모든 벡터를 꺼냄
ids, vecs = everything["ids"], np.array(everything["embeddings"])
vecs = vecs / np.linalg.norm(vecs, axis=1, keepdims=True)

for question in ["챔버 온도는 몇 도를 넘으면 안 되나요?", "니들 침압 기준은?", "LOTO는 언제 부착하나요?"]:
    q = np.array(embed([question])[0])
    t = time.perf_counter()
    scores = vecs @ (q / np.linalg.norm(q))                          # 메모리 창고 방식: 모두와 코사인
    mem = [ids[i] for i in np.argsort(-scores)[:TOP_K]]
    t_mem = time.perf_counter() - t
    t = time.perf_counter()
    chroma = col.query(query_embeddings=[q.tolist()], n_results=TOP_K)["ids"][0]
    t_chroma = time.perf_counter() - t
    print(f"{question}\n  numpy  {mem}\n  chroma {chroma}  같음: {mem == chroma}")
print(f"\n조각 {len(ids)}개에서는 둘 다 1초보다 훨씬 짧습니다 (numpy {t_mem * 1000:.1f}ms, chroma {t_chroma * 1000:.1f}ms).")
