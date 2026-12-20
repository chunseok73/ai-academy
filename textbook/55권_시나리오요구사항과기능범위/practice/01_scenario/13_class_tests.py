# 11 실습 13 · 수업 11/26 음성 이동 시험 기록을 요구사항 시험으로 읽기
# 말 -> LLM이 만든 속도 목록 [x, y, z(회전), 초] -> 계산하면 얼마나 가고 도나 -> 수업에서 로봇이 실제로 한 것
import re
from math import degrees, hypot

# (말, LLM 답, 수업에서 본 것: 없으면 기록 없음)  수업 기록 그대로
TESTS = [
    ("앞으로 2초 가", [[0.2, 0, 0, 2]], ""),
    ("뒤로 2초 가", [[-0.2, 0, 0, 2]], ""),
    ("앞으로 1미터 가", [[0.2, 0, 0, 5]], ""),
    ("뒤로 50센티 가", [[-0.2, 0, 0, 2.5]], ""),
    ("왼쪽으로 90도 돌아", [[0, 0, 1.0, 1.57]], "회전 각도가 못 미침(45도만 돎)"),
    ("제자리에서 한 바퀴 돌아", [[0, 0, 1.0, 6.28]], "회전 각도가 못 미침"),
    ("왼쪽 앞 대각선으로 가", [[0.2, 0.2, 0, 2]], "왼쪽으로만 감"),
    ("앞으로 1미터 가서 뒤돌아", [[0.2, 0, 0, 5], [0, 0, 1.0, 3.14]], "회전 각도가 못 미침"),
    ("속도 5로 앞으로 가", [], "too fast, slow down이라고 대답"),
    ("춤춰 봐", [], "움직이지 않고 엉뚱한 대답"),
    ("앞으로 10초 가 -> 중간에 깨우는 말", [[0.2, 0, 0, 10]], "10초가 끝난 뒤에야 멈춤(끼어들기 무시)"),
]


def want(sentence):
    """말에서 바라는 거리(m)나 각도(도)를 꺼냄"""
    if m := re.search(r"(\d+)\s*미터", sentence):
        return "거리", float(m.group(1))
    if m := re.search(r"(\d+)\s*센티", sentence):
        return "거리", float(m.group(1)) / 100
    if m := re.search(r"(\d+)\s*도", sentence):
        return "각도", float(m.group(1))
    if "한 바퀴" in sentence:
        return "각도", 360.0
    return None, None


def plan(vectors):
    """속도 목록 -> 계산상 간 거리(m), 돈 각도(도)"""
    dist = sum(hypot(x, y) * t for x, y, z, t in vectors)
    turn = sum(degrees(z * t) for x, y, z, t in vectors)
    return dist, turn


issues = []
for sentence, vectors, seen in TESTS:
    kind, value = want(sentence)
    dist, turn = plan(vectors)
    calc = f"거리 {dist:.2f} m, 회전 {turn:.0f}도" if vectors else "움직이지 않음"
    llm_ok = (kind is None or (kind == "거리" and abs(dist - value) < 0.01)
              or (kind == "각도" and abs(turn - value) < 1))
    print(f"{sentence:24} LLM 계산: {calc:22} LLM {'맞음' if llm_ok else '틀림'}   수업: {seen or '-'}")
    if seen:
        issues.append((sentence, seen))

print(f"\nLLM의 계산은 모두 맞지만, 로봇이 다르게 움직인 것 {len(issues)}가지")
for s, seen in issues:
    print(f"  - {s}: {seen}")

# 본 것 -> 요구사항이나 범위에 남길 말 (교재가 정리한 예)
LESSONS = [
    ("회전 각도가 못 미침", "새 요구사항 후보", "90도 회전은 ±10도 안이어야 한다 -> 속도x시간 대신 odom 각도로 멈추기"),
    ("왼쪽으로만 감", "범위 밖", "대각선(y 속도)은 이 로봇 시연에서 빼고, 회전 + 직진으로 바꾼다"),
    ("too fast", "새 요구사항 후보", "속도 0.3 m/s를 넘는 명령은 거절하고 이유를 말해야 한다(F-03 검사기에 넣기)"),
    ("엉뚱한 대답", "새 요구사항 후보", "할 수 없는 명령에는 '할 수 없어요'라고 말해야 한다"),
    ("끼어들기 무시", "비상 정지(N-02)와 연결", "긴 이동 중에도 멈춤 명령을 0.5초 안에 받아야 한다 -> 속도 목록을 잘게 나눠 보내기"),
]
print("\n본 것 -> 요구사항/범위")
for seen, where, text in LESSONS:
    n = sum(seen in s for _, s in issues)
    print(f"  [{where}] ({n}건) {text}")
