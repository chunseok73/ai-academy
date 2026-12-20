# 11 실습 6 · LLM에게 시나리오 초안 받기: 주제마다 JSON으로 받고, 모양과 로봇이 할 수 있는 동작인지 검사
# LLM은 이 PC의 Ollama(qwen2.5:7b). 생각을 넓히는 데 쓰고, 그대로 믿지 않고 검사합니다.
import json
import re

from llm_lib import ask_llm

ACTIONS = {"move", "pick", "place", "say", "wait"}   # 우리 로봇이 할 수 있는 동작(52권)
SYSTEM = """너는 로봇 프로젝트 기획 도우미다. 사용자가 주제를 주면 시연용 시나리오를 JSON 하나로만 답한다.
모양: {"title": "제목", "user": "쓰는 사람의 역할(이름은 쓰지 않음)", "steps": ["1단계", "..."], "actions": ["move", "pick", ...], "risk": "가장 큰 위험 한 가지"}
규칙: steps는 3~5개, 한국어. actions에는 move, pick, place, say, wait 중에서만 순서대로 쓴다. 로봇은 바퀴로 움직이는 작은 로봇 한 대와 팔 하나다."""


def parse(text):
    """답에서 { ... }만 꺼내 JSON으로. 실패하면 None"""
    m = re.search(r"\{.*\}", text, re.S)
    try:
        return json.loads(m.group()) if m else None
    except json.JSONDecodeError:
        return None


def problems(d):
    if d is None:
        return ["JSON이 아님"]
    bad = [f"{k} 없음" for k in ("title", "user", "steps", "actions", "risk") if k not in d]
    steps = d.get("steps", [])
    if not 3 <= len(steps) <= 5:
        bad.append(f"steps {len(steps)}개")
    odd = [a for a in d.get("actions", []) if a not in ACTIONS]
    if odd:
        bad.append(f"못 하는 동작 {len(odd)}개 {odd[:2]}...")
    if re.fullmatch(r"[김이박최정강조윤장임한오서신권황안송류홍][가-힣]{1,2}", str(d.get("user", ""))):
        bad.append("user가 역할이 아니라 사람 이름처럼 보임")
    return bad


for topic in ("물류", "주방/서빙", "요양보호 도우미"):
    text, sec = ask_llm(SYSTEM, f"주제: {topic}")
    d = parse(text)
    bad = problems(d)
    print(f"===== {topic} ({sec:.0f}초) 검사: {'통과' if not bad else ', '.join(bad)}")
    if d:
        print(f"  제목: {d.get('title')}  /  누가: {d.get('user')}")
        for i, s in enumerate(d.get("steps", []), 1):
            print(f"  {i}. {s}")
        print(f"  동작: {d.get('actions')}")
        print(f"  위험: {d.get('risk')}")
    else:
        print(text[:300])
