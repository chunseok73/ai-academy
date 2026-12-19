# 34권 · 8 실습 11 해답: Ollama 응답에서 시간과 속도 계산하기
# 아래 resp는 이 PC에서 llama3.2에 처음 물었을 때 받은 응답의 일부입니다(답 글은 줄임).
# 빈칸 두 줄을 고쳐 각 시간을 "초"로, 속도를 "초당 토큰"으로 바르게 출력하세요.
resp = {
    "model": "llama3.2", "done_reason": "stop",
    "load_duration": 3996158700, "prompt_eval_count": 44, "prompt_eval_duration": 510435000,
    "eval_count": 59, "eval_duration": 3444918000, "total_duration": 7962965000,
}
NS = 1_000_000_000                                        # 빈칸 1: 1초 = 10억 나노초
speed = resp["eval_count"] / (resp["eval_duration"] / NS)  # 빈칸 2: 답 만든 시간(초)으로 나눔

for key in ("load_duration", "prompt_eval_duration", "eval_duration", "total_duration"):
    print(f"{key:22} {resp[key] / NS:8.2f}초")
print(f"속도: 초당 {speed:.1f}토큰")
print("첫 호출에서 불러오기가 차지한 비율:", f"{resp['load_duration'] / resp['total_duration']:.0%}")
