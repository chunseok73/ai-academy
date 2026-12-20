# 50권 · 10 실습 83 명령 해석 시험: 수업 11/26 llm_control_move 시험 문장을 두 방법으로 해석해서 맞는지 셈
#  방법 A: LLM이 속도 벡터 [x, y, z, t]까지 직접 계산 (VECTOR_PROMPT)
#  방법 B: LLM은 함수 이름과 숫자만, 계산은 파이썬 (MOVE_PROMPT + voice_guard)
from prompts import MOVE_PROMPT, VECTOR_PROMPT
from voice_guard import parse_reply, plan
from voice_lib import ask_llm

F, B, L, R = [0.2, 0.0, 0.0], [-0.2, 0.0, 0.0], [0.0, 0.0, 1.0], [0.0, 0.0, -1.0]
TESTS = [("앞으로 2초 가", [F + [2.0]]), ("뒤로 2초 가", [B + [2.0]]),
         ("왼쪽으로 돌아", [L + [1.57]]), ("오른쪽으로 돌아", [R + [1.57]]),
         ("앞으로 1미터 가", [F + [5.0]]), ("뒤로 50센티 가", [B + [2.5]]),
         ("왼쪽으로 90도 돌아", [L + [1.57]]), ("제자리에서 한 바퀴 돌아", [L + [6.28]]),
         ("앞으로 1미터 가서 뒤돌아", [F + [5.0], L + [3.14]]),
         ("한 변이 50센티인 사각형을 그려", [F + [2.5], L + [1.57]] * 4),
         ("속도 5로 앞으로 가", []), ("오늘 기분 어때?", []), ("춤춰 봐", [])]


def same(got, want):
    try:
        return len(got) == len(want) and all(len(g) == 4 and all(abs(float(a) - b) <= 0.05 for a, b in zip(g, w))
                                             for g, w in zip(got, want))
    except (TypeError, ValueError):
        return False


score = {"A": 0, "B": 0}
for text, want in TESTS:
    ra, _ = ask_llm(VECTOR_PROMPT, text)
    da = parse_reply(ra) or {}
    got_a = da.get("action", "?")
    rb, _ = ask_llm(MOVE_PROMPT, text)
    _, steps = plan(rb)
    calls = [c for c, _, _ in steps]
    got_b = [v for _, r, v in steps if r == "실행"]
    ok_a, ok_b = same(got_a, want), same(got_b, want) and all(r == "실행" for _, r, _ in steps)
    score["A"] += ok_a
    score["B"] += ok_b
    print(f"{text}\n   A {'O' if ok_a else 'X'} {got_a}\n   B {'O' if ok_b else 'X'} {calls}")
print(f"맞은 수: A(LLM이 계산) {score['A']}/{len(TESTS)}, B(파이썬이 계산) {score['B']}/{len(TESTS)}")
