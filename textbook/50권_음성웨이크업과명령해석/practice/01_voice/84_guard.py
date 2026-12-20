# 50권 · 10 실습 84 LLM 답을 그대로 실행하면 안 되는 이유 (수업 11/26 "[보안] eval -> ast.literal_eval", "화이트리스트")
from voice_guard import plan

REPLIES = [
    '```json\n{"action": ["forward(1.0)", "turn_left(180)"], "response": "갔다가 돌아볼게요"}\n```',   # 앞뒤에 ``` 표시
    "{'action': ['forward(0.5)', \"track('red')\"], 'response': '따라갈게요'}",                        # 작은따옴표 (파이썬 모양)
    '{"action": ["forward(5)", "turn_right(-90)"], "response": "빠르게 갑니다!"}',                     # 범위 밖
    '{"action": ["twist()", "forward(0.3)"], "response": "몸 풀고 갈게요"}',                            # 수업 PROMPT 예의 twist()
    '{"action": ["forward(print(\'몰래 실행됨\') or 1)"], "response": "네"}',                            # 숫자 자리에 코드
    "오늘은 기분이 좋아요! 무엇을 도와드릴까요?",                                                       # JSON이 아님
    '{"action": [], "response": "춤은 아직 못 춰요"}',
]
for i, text in enumerate(REPLIES, 1):
    response, steps = plan(text)
    if response is None:
        print(f"{i}: 읽을 수 없음 -> 동작 없이 답 전체를 말함")
        continue
    for call, result, value in steps:
        print(f"{i}: {result} {call} {'-> ' + str(value) if result == '실행' else '(' + value + ')'}")
    if not steps:
        print(f"{i}: 동작 없음, 대답 {response!r}")

print("--- 수업 방법: 이름만 허용 목록에서 확인한 뒤 eval")


class soo_action:                                       # 수업 soo_action.py 흉내
    @staticmethod
    def forward(m=1):
        print(f"   ▶ forward({m})")


ALLOWED = {"forward", "back", "turn_left", "turn_right", "track"}
a = "forward(print('몰래 실행됨') or 1)"
if a.split("(")[0] in ALLOWED:                          # 이름은 forward라 통과
    eval(f"soo_action.{a}")                             # 괄호 안의 코드가 먼저 실행됨
