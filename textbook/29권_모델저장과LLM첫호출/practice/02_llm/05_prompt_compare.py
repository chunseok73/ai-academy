# 29권 · 7 실습 5 프롬프트 구성에 따라 답이 달라진다(수업 t02_prompt_compare)
import sys

import requests

URL = "http://localhost:11434/v1/chat/completions"   # 이 PC의 Ollama (인터넷으로 나가지 않음)
MODEL = "qwen2.5:7b-instruct-q4_K_M"


def post(data):
    try:
        return requests.post(URL, json=data, timeout=300).json()
    except requests.ConnectionError:
        sys.exit("Ollama가 켜져 있지 않습니다. 시작 메뉴에서 Ollama를 실행한 뒤 다시 해 보세요.")

question = "장비 점검은 어떻게 하나요?"
job = "당신은 20년 경력의 설비 안전 관리자입니다."                 # 역할
rule = ("신입 사원 교육 자료에 들어갈 내용입니다.\n"                   # 맥락
        "반드시 번호 목록 3단계로, 각 단계는 1줄로 답하고\n"         # 출력 형식
        "마지막 줄에 안전 주의사항 1가지를 추가하세요.")

cases = [
    ("기본", []),
    ("역할", [{"role": "system", "content": job}]),
    ("역할+맥락+출력형식", [{"role": "system", "content": job + "\n" + rule}]),
]
for name, system_part in cases:
    messages = system_part + [{"role": "user", "content": question}]   # system을 앞에
    res = post({"model": MODEL, "messages": messages, "temperature": 0, "seed": 42})
    lines = [ln for ln in res["choices"][0]["message"]["content"].strip().split("\n") if ln.strip()]
    print("-" * 60)
    print(f"[ {name} ] 줄 {len(lines)}개, completion_tokens {res['usage']['completion_tokens']}")
    print("-" * 60)
    if len(lines) <= 6:
        print("\n".join(lines))
    else:
        print("\n".join(lines[:2]))
        print(f"... (가운데 {len(lines) - 4}줄 줄임) ...")
        print("\n".join(ln[:60] for ln in lines[-2:]))
