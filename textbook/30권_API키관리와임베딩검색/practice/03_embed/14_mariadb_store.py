# 30권 · 7 실습 14 임베딩을 MariaDB에 저장하고 검색(수업 t11_db의 mariadb_vector_store.py)
# 표 이름은 .env의 DB_TABLE(study_py_vector_store). 수업의 ai_vector_store와 다른 표입니다.
import json
import math
import os
from pathlib import Path

import pymysql
from dotenv import load_dotenv
from openai import OpenAI
from sample_docs import sample_documents

load_dotenv(Path(__file__).parent.parent / "02_config" / ".env")    # 7 실습 9의 .env를 같이 씀
TABLE = os.getenv("DB_TABLE")
client = OpenAI(base_url=os.getenv("LLM_BASE_URL"), api_key=os.getenv("OPENAI_API_KEY"))


def embed(text):
    return client.embeddings.create(model=os.getenv("EMBED_MODEL"), input=[text]).data[0].embedding


def connect():
    return pymysql.connect(host=os.getenv("DB_HOST"), port=int(os.getenv("DB_PORT")),
                           user=os.getenv("DB_USER"), password=os.getenv("DB_PASS"),
                           database=os.getenv("DB_NAME"), charset="utf8mb4",
                           cursorclass=pymysql.cursors.DictCursor)


conn = connect()
cur = conn.cursor()
# (1) 표 만들기 (없을 때만)
cur.execute(f"""
CREATE TABLE IF NOT EXISTS {TABLE} (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    text TEXT NOT NULL,
    embedding LONGTEXT NOT NULL,
    metadata JSON,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)""")
cur.execute(f"DELETE FROM {TABLE}")             # 실습을 다시 해도 같은 결과가 나오게 비움
cur.execute(f"ALTER TABLE {TABLE} AUTO_INCREMENT = 1")

# (2) 문서 저장: 벡터는 json 글자로
for d in sample_documents:
    cur.execute(f"INSERT INTO {TABLE} (text, embedding, metadata) VALUES (%s, %s, %s)",
                (d["text"], json.dumps(embed(d["text"])), json.dumps(d["metadata"], ensure_ascii=False)))
conn.commit()

# (3) 저장된 모습 (수업: select id, text, metadata from ...)
cur.execute(f"SELECT id, LEFT(text, 15) AS text15, CHAR_LENGTH(embedding) AS emb_chars, metadata FROM {TABLE}")
for row in cur.fetchall():
    print(row)


# (4) 검색: 모든 행을 읽어 파이썬에서 코사인 유사도 (교육용으로 단순하게)
def cosine(v1, v2):
    dot = sum(a * b for a, b in zip(v1, v2))
    return dot / (math.sqrt(sum(a * a for a in v1)) * math.sqrt(sum(b * b for b in v2)))


def similarity_search(query, k=2):
    q = embed(query)
    cur.execute(f"SELECT id, text, embedding FROM {TABLE}")
    scored = [(cosine(q, json.loads(r["embedding"])), r["id"], r["text"]) for r in cur.fetchall()]
    return sorted(scored, reverse=True)[:k]


for query in ["달 기지에서 발견한 것", "미래에서 온 경고"]:
    print(f"검색 {query!r}:", [(i, round(s, 3)) for s, i, _ in similarity_search(query)])
conn.close()
