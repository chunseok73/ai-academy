# 30권 · 7 실습 12 여러 문장의 유사도 표와 질문으로 찾기
import numpy as np
import math

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
EMBED_MODEL = "bge-m3"          # 이 PC의 Ollama에 있는 임베딩 모델 (수업 10/08)

docs = [
    "테스트 소켓의 접촉 저항 기준은 50mΩ 이하이다.",
    "소켓 핀은 10만 회 사용 후 교체한다.",
    "What is the contact resistance limit of a test socket?",
    "점심 메뉴로 김치찌개를 추천합니다.",
    "장비 점검 전에는 반드시 전원을 차단한다.",
]
vecs = np.array([d.embedding for d in client.embeddings.create(model=EMBED_MODEL, input=docs).data])
vecs = vecs / np.linalg.norm(vecs, axis=1, keepdims=True)     # 길이를 1로 맞추면 내적 = 코사인 유사도
sim = vecs @ vecs.T
print("(1) 유사도 표 (문서 0~4)")
print(np.round(sim, 2))

for q in ["소켓 저항은 얼마까지 괜찮아?", "핀 교체 주기", "점심 뭐 먹지?"]:
    qv = np.array(client.embeddings.create(model=EMBED_MODEL, input=[q]).data[0].embedding)
    scores = vecs @ (qv / np.linalg.norm(qv))
    best = np.argsort(scores)[::-1][:2]                       # 높은 순 2개
    print(f"(2) {q!r}:", [(int(i), round(float(scores[i]), 3)) for i in best])
