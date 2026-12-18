# 29권 · 7 실습 4 temperature와 seed: 답이 얼마나 달라지나
import sys

import requests

URL = "http://localhost:11434/v1/chat/completions"   # 이 PC의 Ollama (인터넷으로 나가지 않음)
MODEL = "qwen2.5:7b-instruct-q4_K_M"


def post(data):
    try:
        return requests.post(URL, json=data, timeout=300).json()
    except requests.ConnectionError:
        sys.exit("Ollama가 켜져 있지 않습니다. 시작 메뉴에서 Ollama를 실행한 뒤 다시 해 보세요.")

SYSTEM = "항상 한국어로만 답합니다. 이모지를 쓰지 않습니다."
question = "새로 연 동네 카페의 이름을 하나만 지어 주세요. 이름만 답하세요."


def ask(temperature, seed):
    res = post({"model": MODEL, "temperature": temperature, "seed": seed, "max_tokens": 30,
                "messages": [{"role": "system", "content": SYSTEM},
                             {"role": "user", "content": question}]})
    return res["choices"][0]["message"]["content"].strip()


print("(가) temperature=0, seed=42 세 번:", [ask(0, 42) for _ in range(3)])
print("(나) temperature=1.2, seed 1~3  :", [ask(1.2, s) for s in [1, 2, 3]])
print("(다) temperature=1.2, seed=1 다시:", ask(1.2, 1))
