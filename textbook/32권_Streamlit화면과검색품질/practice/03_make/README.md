# 7 실습 38 질문 재작성 메시지와 순위 함수
이 폴더에 my_rewrite.py를 만들고 함수 두 개를 작성합니다.
1. rewrite_messages(question): LLM에 보낼 [system, user] 두 메시지를 돌려줍니다.
   - system에는 "기술 용어", "한 문장", "설명을 붙이지 말고"가 들어간 재작성 지시를 넣습니다.
   - user 내용은 question 그대로입니다.
2. rank_of(results, target): results는 (점수, {"text": 글, "metadata": {...}})의 목록(점수 높은 순)입니다.
   - target 글자가 들어 있는 첫 조각의 순위를 1부터 세어 돌려주고, 없으면 None을 돌려줍니다.
다 만들면 py 38_make_it_check.py 로 확인합니다.
