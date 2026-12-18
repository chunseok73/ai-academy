# 29권 · 7 실습 1 LLM 첫 호출과 답의 구조(수업 t01_llm_first_call)
import sys

import requests

URL = "http://localhost:11434/v1/chat/completions"   # 이 PC의 Ollama (인터넷으로 나가지 않음)
MODEL = "qwen2.5:7b-instruct-q4_K_M"


def post(data):
    try:
        return requests.post(URL, json=data, timeout=300).json()
    except requests.ConnectionError:
        sys.exit("Ollama가 켜져 있지 않습니다. 시작 메뉴에서 Ollama를 실행한 뒤 다시 해 보세요.")


# (1) 질문과 (2) 요청 조립
question = "반도체 테스트 소켓의 접촉 불량 원인 3가지를 표로 알려줘."
data = {
    "model": MODEL,
    "messages": [{"role": "user", "content": question}],
    "temperature": 0,          # 수업은 0.7. 교재는 결과를 고정하려고 0과 seed를 씀(7 실습 4)
    "seed": 42,
}

# (3) 호출하고 (4) 답 꺼내기
res = post(data)
print(res["choices"][0]["message"]["content"])

# (5) 받은 데이터의 구조
print()
print("- 응답의 키:", list(res.keys()))
print("- model:", res["model"])
print("- choices[0]의 키:", list(res["choices"][0].keys()))
print("- message의 role:", res["choices"][0]["message"]["role"])
print("- finish_reason:", res["choices"][0]["finish_reason"])
print("- 사용 토큰:", res["usage"])
