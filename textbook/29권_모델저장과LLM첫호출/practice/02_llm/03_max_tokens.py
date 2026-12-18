# 29권 · 7 실습 3 max_tokens: 답의 길이 제한과 finish_reason
import sys

import requests

URL = "http://localhost:11434/v1/chat/completions"   # 이 PC의 Ollama (인터넷으로 나가지 않음)
MODEL = "qwen2.5:7b-instruct-q4_K_M"


def post(data):
    try:
        return requests.post(URL, json=data, timeout=300).json()
    except requests.ConnectionError:
        sys.exit("Ollama가 켜져 있지 않습니다. 시작 메뉴에서 Ollama를 실행한 뒤 다시 해 보세요.")

question = "반도체 테스트 소켓의 접촉 불량 원인 3가지를 한 줄씩 알려줘."
for limit in [10, 300]:
    res = post({"model": MODEL, "messages": [{"role": "user", "content": question}],
                "max_tokens": limit, "temperature": 0, "seed": 42})
    answer = res["choices"][0]["message"]["content"]
    print(f"=== max_tokens={limit} ===")
    print(f"finish_reason: {res['choices'][0]['finish_reason']}, "
          f"completion_tokens: {res['usage']['completion_tokens']}, 글자 수: {len(answer)}")
    print("끝부분:", answer.replace("\n", " ")[-40:])
