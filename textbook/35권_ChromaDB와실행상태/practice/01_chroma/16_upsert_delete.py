# 35권 · 8 실습 16 같은 id로 다시 넣기, 고치기(upsert), 지우기
from chroma_lib import embed, open_collection

client, col = open_collection()
before = col.count()
doc = col.get(ids=["chunk000"])["documents"][0]

# (1) 같은 id로 add: 새로 넣지 않음 (경고만 나올 수 있음)
col.add(ids=["chunk000"], embeddings=embed(["수정한 글"]), documents=["수정한 글"],
        metadatas=[{"source": "sample_manual.pdf", "page": 1}])
print("(1) add 뒤 개수:", col.count(), "| 내용 바뀜:", col.get(ids=["chunk000"])["documents"][0] != doc)

# (2) upsert: 있으면 고치고, 없으면 넣음
new = doc + " (2026-12 개정)"
col.upsert(ids=["chunk000", "memo001"], embeddings=embed([new, "점검 메모: 소켓 교체 주기 확인"]),
           documents=[new, "점검 메모: 소켓 교체 주기 확인"],
           metadatas=[{"source": "sample_manual.pdf", "page": 1}, {"source": "memo", "page": 0}])
print("(2) upsert 뒤 개수:", col.count(), "| 끝부분:", col.get(ids=["chunk000"])["documents"][0][-15:])

# (3) delete: id로, 또는 조건으로
col.delete(where={"source": "memo"})
col.upsert(ids=["chunk000"], embeddings=embed([doc]), documents=[doc],            # 원래대로 되돌림
           metadatas=[{"source": "sample_manual.pdf", "page": 1}])
print("(3) memo 지우고 되돌린 뒤 개수:", col.count(), "| 처음과 같음:", col.count() == before)
