# 7 실습 6 LLM에 묻는 함수 만들기
이 폴더에 my_llm.py를 만들고 다음 함수를 작성합니다.
    ask(question, system=None, temperature=0, max_tokens=300, url=URL)
- URL은 "http://localhost:11434/v1/chat/completions", 모델은 "qwen2.5:7b-instruct-q4_K_M"입니다.
- system이 있으면 messages의 맨 앞에 system 메시지, 그 뒤에 user 메시지를 넣습니다. 없으면 user 메시지 하나만.
- requests.post로 보내고, 다음 키를 가진 dict를 돌려줍니다.
  answer(답의 앞뒤 공백을 지운 글), prompt_tokens, completion_tokens, finish_reason
다 만들면 py 06_make_it_check.py 로 확인합니다. 확인 스크립트는 연습 서버로 검사하므로 Ollama가 꺼져 있어도 됩니다.
