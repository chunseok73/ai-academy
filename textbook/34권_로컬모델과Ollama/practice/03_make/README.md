# 8 실습 12 Ollama 호출 함수 만들기
이 폴더에 my_ollama.py를 만들고 다음을 작성합니다. 8 실습 6~10과 ollama_lib.py를 보지 않고 씁니다.
- OllamaError 클래스 (RuntimeError를 이어받음)
- ask(question, model="qwen2.5:7b-instruct-q4_K_M", base="http://localhost:11434", timeout=120) 함수
  - base + "/api/chat"에 POST. 본문은 model, messages([{"role": "user", "content": question}]),
    "stream": False, "options": {"temperature": 0}
  - 돌려주는 값: {"answer": 답 글(앞뒤 공백 없앰), "tokens": eval_count,
    "seconds": eval_duration을 초로 바꿔 소수 둘째 자리까지, "tok_per_s": tokens / seconds를 소수 첫째 자리까지}
  - 서버에 연결할 수 없으면 OllamaError (메시지에 "연결"이 들어감)
  - 응답 코드가 404이면 OllamaError (메시지에 "ollama pull 모델이름"이 들어감)
다 만들면 py 12_make_it_check.py 로 확인합니다. 확인 스크립트는 가짜 Ollama 서버로 검사하므로 진짜 Ollama가 꺼져 있어도 됩니다.
