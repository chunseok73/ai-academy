# 35권 · 8 실습 21 답을 만드는 동안 CPU를 지켜보기
import threading
import time

import psutil
import requests

OLLAMA = "http://localhost:11434"
MODEL = "qwen2.5:7b-instruct-q4_K_M"
requests.post(f"{OLLAMA}/api/generate", json={"model": MODEL}, timeout=300)    # 모델을 미리 올림
result = {}


def generate():
    body = {"model": MODEL, "stream": False, "options": {"temperature": 0, "seed": 42, "num_predict": 80},
            "messages": [{"role": "user", "content": "핸들러 잼이 생기는 원인을 두 문장으로 설명해줘."}]}
    result["r"] = requests.post(f"{OLLAMA}/api/chat", json=body, timeout=300).json()


psutil.cpu_percent()                               # 기준점 (첫 값은 버림)
time.sleep(1)
print("답을 만들기 전 1초:", f"{psutil.cpu_percent():.0f}%")
worker = threading.Thread(target=generate)        # LLM 호출은 따로 돌리고, 여기서는 CPU를 잼
worker.start()
t, samples = time.time(), []
while worker.is_alive():
    time.sleep(1)
    samples.append(psutil.cpu_percent())
    print(f"{time.time() - t:4.0f}초 {samples[-1]:5.0f}% " + "#" * int(samples[-1] / 5))
time.sleep(1)
print("답을 다 만든 뒤 1초:", f"{psutil.cpu_percent():.0f}%")
r = result["r"]
print(f"\n평균 {sum(samples) / len(samples):.0f}%, 최고 {max(samples):.0f}% | 토큰 {r['eval_count']}개,"
      f" 초당 {r['eval_count'] / (r['eval_duration'] / 1e9):.1f}토큰")
print("답:", r["message"]["content"].strip())
