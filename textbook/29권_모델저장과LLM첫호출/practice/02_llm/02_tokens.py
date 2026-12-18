# 29권 · 7 실습 2 토큰 세어 보기: 글자 수와 토큰 수는 다르다
import sys

import requests

URL = "http://localhost:11434/v1/chat/completions"   # 이 PC의 Ollama (인터넷으로 나가지 않음)
MODEL = "qwen2.5:7b-instruct-q4_K_M"


def post(data):
    try:
        return requests.post(URL, json=data, timeout=300).json()
    except requests.ConnectionError:
        sys.exit("Ollama가 켜져 있지 않습니다. 시작 메뉴에서 Ollama를 실행한 뒤 다시 해 보세요.")


def prompt_tokens(text):
    """질문 하나를 보내고, 답은 1토큰만 받아 '질문의 토큰 수'만 본다"""
    res = post({"model": MODEL, "messages": [{"role": "user", "content": text}],
                "max_tokens": 1, "temperature": 0})
    return res["usage"]["prompt_tokens"]


base = prompt_tokens("")                    # 빈 질문에도 붙는 기본 토큰
print(f"빈 질문의 prompt_tokens: {base}")
print("글자 토큰  문장")
for s in ["Hello", "Hello world", "semiconductor test socket",
          "안녕하세요", "안녕하세요 반갑습니다", "반도체 테스트 소켓",
          "12345678", "1234567890123456"]:
    n = prompt_tokens(s) - base
    print(f"{len(s):4d} {n:4d}  {s}")

# 사용료 계산 예 (단가는 설명을 위해 정한 가짜 숫자)
usage = {"prompt_tokens": 56, "completion_tokens": 397}     # 수업 t01의 사용 토큰
PRICE_IN, PRICE_OUT = 150, 600                              # 100만 토큰당 원 (예)
won = usage["prompt_tokens"] / 1e6 * PRICE_IN + usage["completion_tokens"] / 1e6 * PRICE_OUT
print(f"질문 1번 {won:.4f}원, 1만 번이면 {won * 10000:,.0f}원")
