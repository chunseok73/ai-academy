# 52권 · 10 실습 103 운반 LLM 시험 (수업 12/03 16:30~17:08에 말한 문장, 역할 글 두 가지)
# 이 PC의 Ollama qwen2.5로 묻고, 답을 운반 노드와 같은 검사(plan_lib)에 넣어 봄. 로봇은 움직이지 않음
from llm_lib import ask_llm
from plan_lib import read_json, why_bad
from prompts import ANYWHERE, MAP

SAYS = ["빨간 큐브를 집어", "빨간 상자에 넣어", "빨간 큐브를 빨간 상자에 넣어",
        "빨간 큐브랑 파란 큐브를 각자 색 상자에 넣어", "초록 큐브를 부엌에 갖다 놔"]
for title, prompt in [("아무데서나 (ANYWHERE)", ANYWHERE), ("지도에서 (MAP)", MAP)]:
    print(f"===== {title}")
    for say in SAYS:
        text, sec = ask_llm(prompt, say)
        data = read_json(text)
        if not isinstance(data, dict):
            print(f"[{sec:4.1f}초] {say}\n   읽을 수 없음: {text[:80]!r}")
            continue
        calls = [str(c) for c in data.get("action", [])]
        bad = [f"{c}: {why_bad(c)}" for c in calls if why_bad(c)]
        print(f"[{sec:4.1f}초] {say}\n   action {calls}\n   response {data.get('response')!r}  검사: {'통과' if not bad else bad}")
