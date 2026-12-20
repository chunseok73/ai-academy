# 11 실습 39 · 조각 v1: 가짜 planner를 진짜 LLM으로 바꿔 끼우고, 같은 검사기와 시험으로 확인
# 바뀌는 곳은 create_app(planner=...) 한 줄뿐입니다. LLM은 이 PC의 Ollama만 씁니다.
from fastapi.testclient import TestClient

from llm_lib import ask_llm
from mvp.app import create_app
from mvp.planner import fake_plan, llm_plan

SENTENCES = ["물 가져와", "라면 하나 갖다줘", "선반 C에 있는 거 가져와", "물 두 개 가져와", "충전 자리로 돌아가", "춤춰 봐"]
times = []


def planner(text):
    steps, sec = llm_plan(text, ask_llm)
    times.append(sec)
    return steps


client = TestClient(create_app(planner=planner))
ok = 0
for text in SENTENCES:
    r = client.post("/commands", json={"text": text})
    body = r.json()
    if r.status_code == 201:
        ok += 1
        plan = " -> ".join(f"{s['action']}:{s['target']}" for s in body["steps"])
        print(f"{text:16} 201 {plan}  ({times[-1]:.0f}초)")
    else:
        print(f"{text:16} {r.status_code} {body['detail']}  ({times[-1]:.0f}초)")
print(f"\n{len(SENTENCES)}개 가운데 검사 통과 {ok}개, LLM 평균 {sum(times) / len(times):.1f}초")
print("가짜 planner가 같은 말에 낸 계획(비교): 검사는 모두 통과하지만 뜻이 맞는지는 다름")
for text in SENTENCES:
    print(f"  {text:16} " + " -> ".join(f"{s['action']}:{s['target']}" for s in fake_plan(text)))
