# 11 실습 15 · 요구사항을 LLM에게 '사용자 이야기 + 인수 조건(Given/When/Then)'으로 바꾸게 하고, 형식을 코드로 검사
# LLM은 이 PC의 Ollama만 씁니다(외부 전송 없음). 초안일 뿐이니 팀이 읽고 고칩니다.
import json
import re

from llm_lib import ask_llm
from scenario_data import REQS

SYSTEM = """너는 로봇 프로젝트의 요구사항을 사용자 이야기로 바꾸는 도우미다.
JSON 하나만 답한다. 형식:
{"story": "<역할>로서 나는 <원하는 것>을 원한다. 왜냐하면 <이유> 때문이다.",
 "given": "<처음 상태>", "when": "<하는 일>", "then": "<확인할 결과, 숫자가 있으면 숫자 그대로>"}
역할은 작업자, 관제 담당자, 시연 심사자 가운데 하나. 사람 이름은 쓰지 않는다."""

PICK = ["F-02", "F-08", "F-10", "N-02", "N-03"]
STORY = re.compile(r"^(작업자|관제 담당자|시연 심사자)로서 나는 .+을? ?원한다\. 왜냐하면 .+ 때문이다\.?$")


def check_story(req_text, d, how=""):
    """형식과 내용 검사 -> 문제 목록"""
    problems = []
    for key in ("story", "given", "when", "then"):
        if not str(d.get(key, "")).strip():
            problems.append(f"{key} 없음")
    if d.get("story") and not STORY.match(d["story"].strip()):
        problems.append("이야기 형식이 다름")
    nums = re.findall(r"\d+(?:\.\d+)?", req_text)
    for n in nums:
        if n not in str(d.get("then", "")):
            problems.append(f"then에 숫자 {n} 빠짐")
    for n in re.findall(r"\d+(?:\.\d+)?", str(d.get("then", ""))):
        if n not in req_text + how:
            problems.append(f"요구사항에 없는 숫자 {n}")
    return problems


passed = 0
for rid, kind, text, steps, how in REQS:
    if rid not in PICK:
        continue
    answer, sec = ask_llm(SYSTEM, f"요구사항 {rid}: {text}\n확인 방법: {how}")
    try:
        d = json.loads(answer[answer.find("{"): answer.rfind("}") + 1])
    except ValueError:
        d = {}
    problems = check_story(text, d, how) if d else ["JSON 아님"]
    passed += not problems
    print(f"[{rid}] {text}  ({sec:.0f}초)")
    for key in ("story", "given", "when", "then"):
        print(f"   {key:5}: {d.get(key, '')}")
    print("   검사:", "통과" if not problems else ", ".join(problems))
print(f"\n{len(PICK)}개 가운데 형식 검사 통과 {passed}개 -> 통과해도 뜻이 맞는지는 사람이 읽고 확인")

# 사람이 고친 판(N-02): 검사기도 통과하고 뜻도 맞음
FIXED = {"story": "관제 담당자로서 나는 비상 정지 단추로 로봇을 곧바로 세우기를 원한다. 왜냐하면 사람이나 물건과 부딪히기 전에 멈춰야 하기 때문이다.",
         "given": "로봇이 0.2 m/s로 이동 중이다",
         "when": "관제 담당자가 비상 정지 단추를 누른다",
         "then": "0.5초 안에 바퀴가 완전히 멈춘다(영상으로 잰다)"}
print("사람이 고친 N-02:", check_story(REQS[11][2], FIXED, REQS[11][4]) or "통과")
