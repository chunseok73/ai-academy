# 8 실습 23 ChromaDB 저장·검색 함수 만들기
이 폴더에 my_store.py를 만들고 두 함수를 작성합니다. 8 실습 13~17을 보지 않고 씁니다.
- add_chunks(col, source, chunks, vectors)
  - id는 f"{source}#{번호:03d}" (번호는 0부터), 메타데이터는 {"source": source, "chunk": 번호}
  - 같은 문서를 두 번 넣어도 개수가 늘지 않게 upsert를 씁니다.
- search(col, q_vec, k=3, source=None)
  - [(유사도, 글, 메타데이터), ...] 목록을 가까운 순서로 돌려줍니다. 유사도 = 1 - 거리, 소수 넷째 자리까지 round.
  - source를 주면 그 문서에서만 찾습니다 (where).
  - 컬렉션이 비어 있으면 [] 를 돌려줍니다.
다 만들면 py 23_make_it_check.py 로 확인합니다. 확인 스크립트는 메모리 DB와 연습 벡터로 검사하므로 Ollama가 꺼져 있어도 됩니다.
