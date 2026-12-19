# 30권 · 7 실습 15 해답: 코사인 유사도와 높은 순 정렬
vectors = {
    "소켓 저항 기준": [0.9, 0.1, 0.2],
    "소켓 핀 교체": [0.7, 0.6, 0.1],
    "점심 메뉴": [0.1, 0.2, 0.95],
}
query = [0.8, 0.2, 0.1]                                  # "소켓 저항은 얼마까지?"의 벡터라고 함


def cosine(v1, v2):
    dot = sum(x * y for x, y in zip(v1, v2))
    len_1 = sum(x * x for x in v1) ** 0.5                # 빈칸 1: 제곱합의 제곱근
    len_2 = sum(y * y for y in v2) ** 0.5
    return dot / (len_1 * len_2)


scores = {name: round(cosine(query, v), 3) for name, v in vectors.items()}
ranked = sorted(scores.items(), key=lambda t: t[1], reverse=True)  # 빈칸 2: 내림차순
print(ranked)
print("가장 가까운 문서:", ranked[0][0])
