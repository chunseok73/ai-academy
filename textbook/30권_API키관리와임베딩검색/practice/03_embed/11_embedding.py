# 30권 · 7 실습 11 문장을 벡터로 바꾸기(수업 t03_embedding_cosine)
import math

from openai import OpenAI

client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")
EMBED_MODEL = "bge-m3"          # 이 PC의 Ollama에 있는 임베딩 모델 (수업 10/08)

a = "테스트 소켓의 접촉 저항 기준은 얼마인가요?"     # 기준 문장
b = "소켓 콘택트 저항 관리 규격을 알려주세요."       # a와 비슷한 뜻
c = "오늘 점심 메뉴는 무엇인가요?"                  # a와 전혀 다른 뜻

result = client.embeddings.create(model=EMBED_MODEL, input=[a, b, c])
vec_a, vec_b, vec_c = [d.embedding for d in result.data]
print("받은 벡터 수:", len(result.data))
print("벡터의 차원 수:", len(vec_a), len(vec_b), len(vec_c))
print("a 벡터의 앞 5개:", [round(x, 4) for x in vec_a[:5]])


def cosine(v1, v2):                       # 두 벡터가 이루는 각도로 비교
    dot = sum(x * y for x, y in zip(v1, v2))        # 내적
    len_1 = sum(x * x for x in v1) ** 0.5           # v1의 길이
    len_2 = sum(y * y for y in v2) ** 0.5           # v2의 길이
    return dot / (len_1 * len_2)


print(f"a와 b의 유사도 = {cosine(vec_a, vec_b):.4f}")
print(f"a와 c의 유사도 = {cosine(vec_a, vec_c):.4f}")
print(f"a 벡터의 길이 = {math.sqrt(sum(x * x for x in vec_a)):.4f}")
