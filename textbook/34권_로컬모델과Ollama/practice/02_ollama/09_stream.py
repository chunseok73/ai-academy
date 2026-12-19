# 34권 · 8 실습 9 스트리밍: 답을 조각으로 받기 (수업 10/13 rag.py의 ask_llm_stream)
import json
import time

import requests

URL = "http://localhost:11434/v1/chat/completions"
body = {"model": "qwen2.5:7b-instruct-q4_K_M", "temperature": 0, "seed": 42, "max_tokens": 120,
        "messages": [{"role": "user", "content": "설비 점검 전 안전 확인 3가지를 번호 목록으로."}],
        "stream": True}                       # 모델 서버에게: 조각으로 보내 달라


def ask_stream(body):
    # requests의 stream=True: 다 받을 때까지 기다리지 말고 오는 대로 읽게 해 달라
    with requests.post(URL, json=body, stream=True, timeout=300) as res:
        res.raise_for_status()
        res.encoding = "utf-8"                # SSE는 UTF-8 (안 정하면 한글이 깨질 수 있음)
        for raw in res.iter_lines(decode_unicode=True):
            if not raw.startswith("data:"):
                continue                      # 빈 줄 건너뜀
            data = raw[5:].strip()
            if data == "[DONE]":              # 끝 표시
                return
            piece = json.loads(data)["choices"][0]["delta"].get("content")
            if piece:
                yield piece


requests.post("http://localhost:11434/api/generate", json={"model": body["model"]}, timeout=300)  # 모델만 미리 올림
t = time.time()
first, pieces = None, []
for piece in ask_stream(body):
    if first is None:
        first = time.time() - t
    pieces.append(piece)
    print(piece, end="", flush=True)          # 화면에서는 글자가 차례로 나타남
total = time.time() - t
print(f"\n\n조각 {len(pieces)}개 | 첫 조각까지 {first:.1f}초 | 전체 {total:.1f}초")
print("처음 조각 5개:", pieces[:5])
