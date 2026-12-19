# 35권 · 8 실습 20 모델을 올리면 메모리가 얼마나 늘까
import time

import psutil
import requests

OLLAMA, GB = "http://localhost:11434", 2 ** 30


def ollama_rss():
    """Ollama 서버(ollama.exe)와 그 아래에서 모델을 돌리는 프로세스들이 쓰는 메모리 (이름과 메모리만 봄)"""
    total, names = 0, []
    for p in psutil.process_iter(["name"]):
        if (p.info["name"] or "").lower() == "ollama.exe":            # 서버
            for q in [p] + p.children(recursive=True):                # 서버가 띄운 하위 프로세스까지
                if q.name().lower() != "conhost.exe":
                    total += q.memory_info().rss
                    names.append(q.name())
    return total / GB, ", ".join(sorted(set(names), key=names.index)) + f" ({len(names)}개)"


def unload_all():
    for m in requests.get(f"{OLLAMA}/api/ps").json()["models"]:
        requests.post(f"{OLLAMA}/api/generate", json={"model": m["name"], "keep_alive": 0})
    time.sleep(2)


unload_all()
for model in ["llama3.2", "qwen2.5:7b-instruct-q4_K_M"]:
    before, n = ollama_rss()
    free_before = psutil.virtual_memory().available / GB
    requests.post(f"{OLLAMA}/api/generate", json={"model": model, "keep_alive": "5m"}, timeout=300)  # 올리기만
    after, n2 = ollama_rss()
    size = next(m["size"] for m in requests.get(f"{OLLAMA}/api/ps").json()["models"] if m["name"].startswith(model))
    print(f"{model}")
    print(f"  프로세스: {n} -> {n2}")
    print(f"  메모리 {before:.1f}GB -> {after:.1f}GB (+{after - before:.1f}GB)")
    print(f"  이 PC의 남은 메모리 {free_before:.1f}GB -> {psutil.virtual_memory().available / GB:.1f}GB"
          f" | ollama ps 크기 {size / 10**9:.1f}GB")
    unload_all()
