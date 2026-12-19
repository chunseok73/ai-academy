# 7 실습 16 벡터 검색 함수 만들기
이 폴더에 my_search.py를 만들고 다음 함수를 작성합니다.
    search(query_vec, docs, k=3, filter=None, threshold=0.0)
- docs는 {"text": 글, "embedding": 벡터(list), "metadata": dict}의 목록입니다.
- filter(dict)가 있으면 metadata에 그 키가 모두 있고 값도 같은 문서만 봅니다.
- 질문 벡터와 문서 벡터의 코사인 유사도가 threshold 이상인 문서만 남깁니다.
- (점수, text) 튜플을 점수가 높은 순으로 k개 담은 list를 돌려줍니다.
다 만들면 py 16_make_it_check.py 로 확인합니다. 작은 벡터로 검사하므로 Ollama가 없어도 됩니다.
