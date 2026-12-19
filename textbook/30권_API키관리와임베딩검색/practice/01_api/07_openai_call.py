# 30권 · 7 실습 7 openai 라이브러리로 호출하기(수업 test_key_openai.py)
from openai import OpenAI

MODEL = "qwen2.5:7b-instruct-q4_K_M"
# 수업: client = OpenAI(api_key=key)  -> OpenAI 회사 서버로 요청
# 교재: 접속 주소(base_url)만 이 PC의 Ollama로 바꿈. Ollama는 키를 검사하지 않아 아무 글자나 넣음
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

response = client.chat.completions.create(
    model=MODEL,
    temperature=0.1,      # 0.0 ~ 2.0
    seed=42,
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "2002년 월드컵 4위 팀은 어디야? 한 문장으로 답해."},
    ],
)
print(response.choices[0].message.content)

# 29권은 dict(res["choices"][0]...)였고, 여기서는 객체(점으로 접근)
print()
print("- 자료형:", type(response).__name__)
print("- model:", response.model)
print("- finish_reason:", response.choices[0].finish_reason)
print("- 토큰:", response.usage.prompt_tokens, "+", response.usage.completion_tokens,
      "=", response.usage.total_tokens)
print("- dict로 바꾸면 키:", list(response.model_dump().keys())[:5])
