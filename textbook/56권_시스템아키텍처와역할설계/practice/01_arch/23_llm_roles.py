# 11 실습 23 · LLM에게 "이 일은 어느 구성요소가 맡나"를 묻고 팀의 설계와 비교
# LLM은 이 PC의 Ollama만 씁니다. 답이 다르면 누가 맞는지 이유를 적어 봅니다.
import json

from arch_data import COMPONENTS
from llm_lib import ask_llm

# (할 일, 팀이 정한 주인, 이유)
JOBS = [
    ("작업자의 말을 할 일 목록 JSON으로 바꾸기", "llm", "모델이 관제 PC의 GPU에 있음"),
    ("LLM이 만든 할 일 목록에 move, pick, place, say만 있는지 검사", "api", "검사는 규칙이라 코드로, 한 곳에서"),
    ("작업 상태를 대기에서 완료로 바꿔 저장", "db", "기록은 DB에"),
    ("로봇 위치를 1초마다 화면에 보내기", "api", "WebSocket을 여는 쪽"),
    ("비상 정지를 0.5초 안에 바퀴까지 전달", "bridge", "로봇 안에서 /cmd_vel 0을 바로 냄"),
    ("빨간 큐브를 카메라로 찾기", "robot", "카메라가 로봇에 있음"),
    ("오늘 작업의 평균 걸린 시간 그래프", "web", "DB에서 읽어 화면에서 그림"),
    ("선반 A의 좌표로 이동", "robot", "Nav2가 로봇에 있음"),
]

comp_text = "\n".join(f"- {k}: {v[0]}, {v[1]}, {v[2]}" for k, v in COMPONENTS.items())
SYSTEM = f"""너는 로봇 시스템 설계를 돕는다. 구성요소는 다음과 같다.
{comp_text}
사용자가 주는 일마다 가장 알맞은 구성요소 이름 하나를 고른다.
JSON 하나만 답한다. 형식: {{"answers": [{{"job": 번호, "component": "이름", "why": "짧은 이유"}}]}}"""
user = "\n".join(f"{i}. {job}" for i, (job, _, _) in enumerate(JOBS, 1))

answer, sec = ask_llm(SYSTEM, user)
try:
    got = {int(a["job"]): a for a in json.loads(answer[answer.find("{"): answer.rfind("}") + 1])["answers"]}
except (ValueError, KeyError, TypeError):
    got = {}
print(f"LLM 답 {sec:.0f}초")
same = 0
for i, (job, mine, why) in enumerate(JOBS, 1):
    a = got.get(i, {})
    llm = a.get("component", "?")
    ok = llm == mine
    same += ok
    print(f"{i}. {job}\n   팀: {mine:7} LLM: {llm:7} {'같음' if ok else '다름'}  LLM 이유: {a.get('why', '-')}")
bad = [a.get("component") for a in got.values() if a.get("component") not in COMPONENTS]
print(f"\n{len(JOBS)}개 가운데 같은 것 {same}개, 목록에 없는 이름 {len(bad)}개 {bad if bad else ''}")
print("다른 것은 '어느 쪽이 맞나'보다 '왜 그렇게 나눴나'를 적어 두는 데 씁니다.")
