# 60권 · LLM 묻기 (52권 llm_lib.py와 같음): 이 PC의 Ollama qwen2.5
import json
import time
import urllib.request

OLLAMA = "http://localhost:11434/v1"
LLM_MODEL = "qwen2.5:7b-instruct-q4_K_M"


def ask_llm(system, user, model=LLM_MODEL):
    """역할 글(system) + 사용자 말 -> 대답 글, 걸린 초 (temperature 0, seed 42로 되도록 같은 답)"""
    body = {"model": model, "temperature": 0, "seed": 42,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}]}
    req = urllib.request.Request(OLLAMA + "/chat/completions", json.dumps(body).encode(), {"Content-Type": "application/json"})
    t0 = time.perf_counter()
    with urllib.request.urlopen(req, timeout=300) as r:
        text = json.load(r)["choices"][0]["message"]["content"]
    return text.strip(), time.perf_counter() - t0
