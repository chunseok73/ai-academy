# 7 실습 26 RAG 프롬프트 만드는 함수
이 폴더에 my_rag.py를 만들고 build_messages(question, results) 함수를 작성합니다.
- results는 (점수, {"text": 글, "metadata": {"page": 번호}})의 목록입니다. 점수가 높은 순서로 정렬되어 있지 않을 수도 있습니다.
- results가 비어 있으면 None을 돌려줍니다 (LLM을 부르지 않기 위해).
- 돌려주는 값은 [system 메시지, user 메시지] 두 개의 목록입니다.
- system에는 "문서에 답이 없으면 '문서에서 찾을 수 없습니다'라고 답하라"는 규칙을 넣습니다.
- user에는 점수가 높은 순으로 "[p.페이지] 글"을 한 줄씩 넣고, 그 뒤에 질문을 넣습니다.
다 만들면 py 26_make_it_check.py 로 확인합니다.
