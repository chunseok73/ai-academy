# 34권 · 8 실습 6 requests로 첫 호출 (수업 10/08 t01_llm_first_call.py)
# openai 라이브러리 없이, 웹 요청(HTTP POST)만으로 LLM을 부릅니다.
import requests

# (1) 모델 URL: OpenAI와 같은 모양의 주소 (/v1/...)
URL = "http://localhost:11434/v1/chat/completions"
MODEL = "qwen2.5:7b-instruct-q4_K_M"
# (2) 질문
question = "반도체 테스트 소켓의 접촉 불량 원인 3가지를 표 형식으로 출력해줘."
# (3) 요청 조립 (수업은 temperature 0.7, 교재는 결과를 비교하려고 0과 seed)
# qwen2.5는 가끔 중국어를 섞으므로(29권) system 메시지로 언어를 정함
data = {"model": MODEL, "messages": [{"role": "system", "content": "반드시 한국어로만 답하세요."},
                                     {"role": "user", "content": question}],
        "temperature": 0, "seed": 42, "max_tokens": 300}
# (4) 호출
response = requests.post(URL, json=data, timeout=300)
# (5) 답변
body = response.json()
print(body["choices"][0]["message"]["content"])
# (6) 답변 구조
print()
print("- 상태 코드:", response.status_code)
print("- 응답 상위 키:", list(body.keys()))
print("- 사용 토큰:", body["usage"])
