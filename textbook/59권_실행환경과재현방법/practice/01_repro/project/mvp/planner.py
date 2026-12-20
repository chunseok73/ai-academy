# 59권(58권에서 가져옴) · 말 -> 계획. 처음에는 규칙으로 만든 가짜(fake_plan), 나중에 LLM(llm_plan)으로 바꿔 끼움
import json

ITEMS = {"물": ("선반 A", "빨강"), "라면": ("선반 B", "초록"), "휴지": ("선반 C", "파랑")}


def fake_plan(text):
    """정해진 말만 아는 가짜. 걷는 뼈대를 먼저 세우는 데 씀"""
    for item, (shelf, color) in ITEMS.items():
        if item in text:
            return [{"action": "move", "target": shelf}, {"action": "pick", "target": color},
                    {"action": "move", "target": "포장대"}, {"action": "place", "target": "상자"},
                    {"action": "say", "target": f"{item}을 가져왔어요"}]
    if "돌아가" in text:
        return [{"action": "move", "target": "충전 자리"}]
    return [{"action": "say", "target": "할 수 없어요"}]


SYSTEM = """너는 창고 로봇의 계획을 만든다. JSON 목록 하나만 답한다.
동작은 move(장소), pick(색), place(상자), say(말) 넷뿐이다.
장소: 선반 A, 선반 B, 선반 C, 포장대, 충전 자리. 물건: 물=선반 A 빨강, 라면=선반 B 초록, 휴지=선반 C 파랑.
예: "물 가져와" -> [{"action":"move","target":"선반 A"},{"action":"pick","target":"빨강"},{"action":"move","target":"포장대"},{"action":"place","target":"상자"}]
할 수 없는 일이면 [{"action":"say","target":"할 수 없어요"}]"""


def llm_plan(text, ask):
    """ask(system, user) -> (답 글, 초). 답에서 [ ... ]만 꺼내 읽음. 못 읽으면 빈 목록"""
    answer, sec = ask(SYSTEM, text)
    try:
        return json.loads(answer[answer.find("["): answer.rfind("]") + 1]), sec
    except ValueError:
        return [], sec
