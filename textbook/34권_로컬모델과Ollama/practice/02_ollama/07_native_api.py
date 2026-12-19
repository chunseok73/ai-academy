# 34권 · 8 실습 7 Ollama 고유 API(/api/chat): 옵션과 시간 정보
import json

import requests

URL = "http://localhost:11434/api/chat"        # /v1이 아닌 Ollama 고유 주소
data = {
    "model": "qwen2.5:7b-instruct-q4_K_M",
    "messages": [{"role": "user", "content": "칠러(냉각기)가 하는 일을 한 문장으로 설명해줘."}],
    "stream": False,                           # 고유 API는 기본이 stream=True (조각으로 옴)
    "options": {"temperature": 0, "seed": 42, "num_predict": 100, "num_ctx": 4096},
    "keep_alive": "5m",                        # 답한 뒤 5분 동안 메모리에 둠
}
body = requests.post(URL, json=data, timeout=300).json()

print("답:", body["message"]["content"].strip())
print("\n응답 키:", list(body.keys()))
ns = 1_000_000_000                             # 시간 값은 나노초
print(f"모델 불러오기  load_duration        {body['load_duration'] / ns:6.2f}초")
print(f"질문 읽기      prompt_eval_duration {body['prompt_eval_duration'] / ns:6.2f}초 ({body['prompt_eval_count']}토큰)")
print(f"답 만들기      eval_duration        {body['eval_duration'] / ns:6.2f}초 ({body['eval_count']}토큰)")
print(f"전체           total_duration       {body['total_duration'] / ns:6.2f}초")
print(f"속도: 초당 {body['eval_count'] / (body['eval_duration'] / ns):.1f}토큰, 끝난 이유: {body['done_reason']}")
print("\n같은 질문의 요청 본문(JSON):", json.dumps(data, ensure_ascii=False)[:90], "...")
