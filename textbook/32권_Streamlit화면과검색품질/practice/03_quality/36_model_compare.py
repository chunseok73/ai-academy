# 32권 · 7 실습 36 같은 근거, 다른 모델 (수업 10/12 t09x_model_compare)
import time

from rag_lib import DATA, MemoryStore, client, pdf_chunks

MODELS = [
    ("llama3.2", "Meta 3B - 가장 가벼움"),
    ("gemma3:4b", "Google 4B - 가벼운 다국어"),
    ("qwen2.5:7b-instruct-q4_K_M", "Alibaba 7B - 이 과정 기본 / Apache 2.0"),
    ("exaone3.5:7.8b", "LG 7.8B - 한국어 특화 / 연구·교육용"),
    ("llama3.1:8b", "Meta 8B - 3B와 같은 계열, 크기만 큼"),
]
QUESTIONS = [
    ("Q1 매뉴얼 용어", "챔버 온도는 몇 도를 넘으면 안 되나요?"),
    ("Q2 현장 말투", "핸들러가 자꾸 걸리는데 왜 그래요?"),
    ("Q3 매뉴얼에 없음", "이 설비 가격이 얼마인가요?"),
]
SYSTEM = (
    "당신은 20년 경력의 장비기술팀 베테랑으로, 현장 동료의 질문에 한국어로 답합니다.\n"
    "규칙:\n"
    "1. 아래 [근거] 안에서만 답한다.\n"
    "2. 근거에 없는 내용을 물으면 '매뉴얼에서 확인되지 않습니다.'라고만 답한다.\n"
    "3. 모든 문장 끝에 그 문장의 근거 번호를 (근거1)처럼 붙인다.\n"
    "4. 답변은 3문장 이내로 짧게 한다."
)

# (1) 이 PC에 받아 둔 모델만 (ollama list와 같은 목록)
installed = {m.id for m in client.models.list()}
store = MemoryStore(pdf_chunks(DATA / "sample_manual.pdf", 300, 50))
searched = {}                                   # 근거는 모든 모델에 똑같이
for label, q in QUESTIONS:
    searched[label] = "".join(f"[근거{i} | {c['metadata']['page']}페이지]\n{c['text']}\n\n"
                              for i, (_, c) in enumerate(store.search(q, k=3), start=1))

# (2) 모델 × 질문
results = {}
for model, desc in MODELS:
    if model not in installed and model + ":latest" not in installed:
        print(f"\n=== {model} ({desc}) : 이 PC에 없음 - 건너뜀 (ollama pull {model})")
        continue
    print(f"\n=== {model} ({desc})")
    results[model] = {}
    for label, q in QUESTIONS:
        t0 = time.time()
        r = client.chat.completions.create(
            model=model, temperature=0, seed=42, max_tokens=400,
            messages=[{"role": "system", "content": SYSTEM},
                      {"role": "user", "content": f"{searched[label]}[질문]\n{q}"}])
        answer, sec = r.choices[0].message.content.strip(), time.time() - t0
        results[model][label] = (answer, sec, r.usage.completion_tokens)
        print(f"[{label}] {q}")
        print("  " + answer.replace("\n", "\n  "))

# (3) 요약 채점표 (한국어 어투는 위 답을 눈으로 비교)
print(f"\n{'모델':<28}{'환각 억제':<8}{'출처 표기':<8}")
for model, res in results.items():
    hallu = "O" if "확인되지 않" in res["Q3 매뉴얼에 없음"][0] else "X"
    src = "O" if "(근거" in res["Q1 매뉴얼 용어"][0] else "X"
    print(f"{model:<30}{hallu:<11}{src}")
