# 29권 · 7 실습 6 해답 예: LLM에 묻고 답과 토큰 수를 돌려주는 함수
import requests

URL = "http://localhost:11434/v1/chat/completions"
MODEL = "qwen2.5:7b-instruct-q4_K_M"


def ask(question, system=None, temperature=0, max_tokens=300, url=URL):
    messages = [{"role": "system", "content": system}] if system else []
    messages.append({"role": "user", "content": question})
    data = {"model": MODEL, "messages": messages,
            "temperature": temperature, "max_tokens": max_tokens}
    res = requests.post(url, json=data, timeout=300).json()
    choice = res["choices"][0]
    return {
        "answer": choice["message"]["content"].strip(),
        "prompt_tokens": res["usage"]["prompt_tokens"],
        "completion_tokens": res["usage"]["completion_tokens"],
        "finish_reason": choice["finish_reason"],
    }


if __name__ == "__main__":
    r = ask("파이썬을 한 문장으로 소개해 줘.", system="항상 한국어로만 답합니다.")
    print(r)
