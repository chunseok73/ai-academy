"""반복문 시범 문제 '점수 리스트로 평균과 최고점 구하기'(1.3.2-book-03-23)의 단계 학습 도움을 만듭니다.

  python tools/study_guide/build_1.3.2-book-03-23.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blocks import build_and_save, code, items, note, reveal, step, table, text  # noqa: E402

PROBLEM_ID = "1.3.2-book-03-23"
SCORES = [78, 92, 85, 64, 97, 88]


def trace_rows():
    """반복 회차마다 세 변수의 변화. 문제의 데이터로 직접 계산해요."""
    total, best, high = 0, SCORES[0], 0
    rows = [["준비", "-", "0", f"{best}", "0"]]
    for number, s in enumerate(SCORES, 1):
        old_total, old_best, old_high = total, best, high
        total += s
        if s > best:
            best = s
        if s >= 90:
            high += 1
        rows.append([
            f"{number}회", str(s),
            f"{old_total} + {s} = {total}",
            f"{old_best} → {best}" if best != old_best else f"{best} (그대로)",
            f"{old_high} → {high}" if high != old_high else f"{high} (그대로)",
        ])
    return rows, total, best, high


ROWS, TOTAL, BEST, HIGH = trace_rows()

analysis = {"key": "analysis", "blocks": [
    text("결과는 세 줄이에요. 평균, 최고점, 90점 이상 인원. 조건은 두 가지예요. for 반복은 한 번만 쓰고, sum과 max 함수는 쓰지 않아요."),
    table(["구할 것", "반복 안에서 할 일", "반복이 끝난 뒤 할 일"], [
        ["합계(평균용)", "점수를 하나씩 더하기", "합계 ÷ 개수로 평균 계산"],
        ["최고점", "지금까지의 최고점보다 크면 바꾸기", "출력"],
        ["90점 이상 인원", "90 이상이면 1 늘리기", "출력"],
    ], caption="한 번의 반복에서 세 가지를 함께 처리"),
    text("작업 순서는 '변수 준비 → 반복하며 하나씩 갱신 → 반복이 끝나면 계산·출력'이에요. 반복 안에서 하는 일과 반복이 끝난 뒤 하는 일을 나누는 것이 이 문제의 핵심이에요."),
    code("평균: 84.0\n최고점: 97\n90점 이상: 2 명", language="text", caption="문제에서 요구한 최종 출력"),
]}

concepts = {"key": "concepts", "blocks": [
    table(["개념", "뜻", "예"], [
        ["for 변수 in 리스트:", "리스트의 값을 앞에서부터 하나씩 변수에 담아 아래 블록을 반복", "for s in scores:"],
        ["누적 변수", "반복 전에 시작값을 정하고, 반복할 때마다 조금씩 바꾸는 변수", "total = 0 → total += s"],
        ["+=", "기존 값에 더해 다시 담기", "total += s 는 total = total + s"],
        ["들여쓰기", "공백 4칸 들여쓴 줄만 반복 안에서 실행", "반복이 끝난 뒤의 print는 들여쓰지 않음"],
        ["len(리스트)", "값의 개수", "len(scores) → 6"],
        ["/", "나눗셈. 결과는 항상 소수(float)", "504 / 6 → 84.0"],
    ]),
    text("SQL이라면 SELECT AVG(score), MAX(score), SUM(CASE WHEN score >= 90 THEN 1 ELSE 0 END) 한 문장이에요. 이 집계 함수들은 DB가 안에서 행을 하나씩 훑으며 계산해요. 이 문제는 그 '하나씩 훑는 과정'을 직접 쓰는 연습이라 SQL과 한 줄씩 대응되지는 않아요. 결과를 검산할 때만 비교해요."),
    code("""
for s in [3, 1, 2]:
    print("이번 값:", s)
print("반복 끝")
""", run="fresh", caption="for가 값을 하나씩 꺼내는 모습"),
]}

inspect = {"key": "inspect", "title": "03. 주어진 데이터 확인 (0단계)", "blocks": [
    text("반복할 대상을 먼저 봐요. 값이 몇 개인지, 첫 값은 무엇인지 알면 변수의 시작값을 정할 때 도움이 돼요."),
    code("""
print(scores)
print(type(scores), len(scores))
print(scores[0])
""", run="shared"),
    text("정수 6개가 든 리스트예요. 위치 번호는 0부터 시작해서 scores[0]이 첫 점수 78이에요. 손으로 합계를 구해 두면(78 + 92 + 85 + 64 + 97 + 88 = 504) 나중에 결과를 검증하기 쉬워요."),
]}

plan = {"key": "plan", "blocks": [
    items(
        "합계 total, 최고점 best, 90점 이상 인원 high를 반복 전에 준비한다.",
        "점수를 하나씩 꺼낸다.",
        "꺼낸 점수를 합계에 더한다.",
        "꺼낸 점수가 지금 최고점보다 크면 최고점을 바꾼다.",
        "꺼낸 점수가 90 이상이면 인원을 1 늘린다.",
        "반복이 끝나면 평균(합계 ÷ 개수)을 계산하고 세 줄을 출력한다.",
        ordered=True,
    ),
    note("한꺼번에 쓰지 말고, 반복으로 값 꺼내기 → 합계 → 최고점 → 인원 순서로 하나씩 더하며 실행해 보세요. 반복 안에 print를 잠깐 넣으면 변수가 바뀌는 모습을 볼 수 있어요."),
]}

step1 = step("1단계. 점수를 하나씩 꺼내기", [r"(?m)^\s*for\b"],
    reveal("think",
        text("점수 6개를 하나씩 다루려면 어떤 문법이 필요할까요? 꺼낸 점수 하나를 담을 변수 이름은 무엇으로 할까요?")),
    reveal("concept",
        text("for s in scores: 는 scores의 값을 앞에서부터 하나씩 s에 담고, 그때마다 아래에 들여쓴 줄을 실행해요. 값이 6개이므로 6번 반복해요. s는 반복할 때마다 새 값으로 바뀌어요.")),
    reveal("code",
        code("""
for s in scores:
    print(s)
""")),
    reveal("result",
        code("""
for s in scores:
    print(s)
""", run="isolated")),
    reveal("explain",
        text("점수가 한 줄에 하나씩, 리스트 순서대로 6번 출력됐어요. 반복이 제대로 도는지 확인했으니 이 print는 다음 단계에서 지우거나 다른 내용으로 바꿔요."),
        note("for 줄 끝의 콜론(:)을 빠뜨리면 SyntaxError, 다음 줄을 들여쓰지 않으면 IndentationError가 나요.", tone="warn")),
)

step2 = step("2단계. 합계 누적하기", [r"\+=\s*[A-Za-z_]"],
    reveal("think",
        text("점수를 하나씩 더해 가려면 '지금까지의 합계'를 어딘가에 기억해야 해요. 그 변수는 반복 안에서 만들까요, 반복 전에 만들까요? 시작값은 얼마여야 할까요?")),
    reveal("concept",
        text("누적 변수는 반복 전에 한 번만 시작값을 정해요. 합계는 아무것도 더하지 않은 상태인 0에서 시작해요. 반복 안에서 total += s 를 하면 회차마다 이번 점수가 더해져요."),
        text("total = 0 을 반복 안에 넣으면 회차마다 0으로 돌아가서 마지막 점수만 남아요.")),
    reveal("code",
        code("""
total = 0
for s in scores:
    total += s
    print(s, total)    # 확인용: 회차마다 합계가 어떻게 바뀌는지
""")),
    reveal("predict",
        text("첫 회차가 끝나면 total은 78이에요. 둘째 회차, 셋째 회차 뒤에는 얼마일까요?")),
    reveal("result",
        code("""
total = 0
for s in scores:
    total += s
    print(s, total)    # 확인용
""", run="shared")),
    reveal("explain",
        text("합계가 78, 170, 255…로 늘어 마지막에 504가 됐어요. 손으로 구한 합계와 같아요."),
        code("""
for s in scores:
    total = 0
    total += s
print(total)
""", run="starter", caption="잘못된 예: 시작값을 반복 안에 둔 경우 (마지막 점수만 남음)")),
)

step3 = step("3단계. 최고점 갱신하기", [r"if\s+\w+\s*>=?\s*[A-Za-z_]\w*\s*:"],
    reveal("think",
        text("max 없이 가장 큰 값을 찾는다면, 점수를 하나씩 보면서 무엇과 비교해야 할까요? '지금까지 본 것 중 최고점'의 시작값은 무엇이 좋을까요?")),
    reveal("concept",
        text("best에 '지금까지의 최고점'을 기억하고, 이번 점수 s가 best보다 크면 best를 s로 바꿔요. 시작값은 첫 점수 scores[0]으로 두면 안전해요. 0으로 시작하면 이 문제에서는 맞지만, 점수가 모두 음수인 목록이라면 0이 남는 오류가 생겨요.")),
    reveal("code",
        code("""
best = scores[0]
for s in scores:
    if s > best:
        best = s
    print(s, best)     # 확인용
""")),
    reveal("result",
        code("""
best = scores[0]
for s in scores:
    if s > best:
        best = s
    print(s, best)     # 확인용
""", run="shared")),
    reveal("explain",
        text("best는 78에서 시작해 92를 만나 92로, 97을 만나 97로 바뀌고, 그보다 작은 점수에서는 그대로였어요. if 줄은 반복 안(공백 4칸), best = s 는 if 안(공백 8칸)이에요."),
        note("실제 코드에서는 2단계의 합계와 이 최고점 갱신을 같은 for 안에 함께 넣어요. 문제 조건이 '반복은 한 번'이기 때문이에요. 지금은 하나씩 확인하려고 나눠 보았어요.")),
)

step4 = step("4단계. 90점 이상 인원 세기", [r">=\s*90"],
    reveal("think",
        text("인원을 센다는 것은 조건에 맞을 때마다 1을 더하는 것이에요. 시작값은 얼마이고, 1을 더하는 줄은 if 안에 있어야 할까요, 밖에 있어야 할까요?")),
    reveal("concept",
        text("high = 0 으로 시작해서 if s >= 90: 안에서 high += 1 을 해요. 이것은 최고점 if와 별개의 조건이므로 elif가 아니라 따로 if를 써요. 97은 최고점도 바꾸고 인원도 늘려야 하기 때문이에요.")),
    reveal("code",
        code("""
total = 0
best = scores[0]
high = 0
for s in scores:
    total += s
    if s > best:
        best = s
    if s >= 90:
        high += 1
    print(s, total, best, high)   # 확인용
""")),
    reveal("result",
        code("""
total = 0
best = scores[0]
high = 0
for s in scores:
    total += s
    if s > best:
        best = s
    if s >= 90:
        high += 1
    print(s, total, best, high)   # 확인용
""", run="shared")),
    reveal("explain",
        text("92와 97에서만 high가 늘어 2가 됐어요. 세 변수가 한 번의 반복 안에서 함께 갱신되는 것을 확인했어요. 06의 추적표와 같은 숫자인지 비교해 보세요."),
        note("if s > best: … elif s >= 90: 처럼 elif로 이으면 97처럼 최고점을 바꾼 점수는 인원에 들어가지 않아요. 서로 상관없는 조건은 각각 if로 써요.", tone="warn")),
)

step5 = step("5단계. 반복이 끝난 뒤 평균 계산과 출력", [r"len\s*\(\s*scores\s*\)"],
    reveal("think",
        text("평균은 합계가 다 모인 뒤에 한 번만 계산해요. 그 줄은 반복 안에 있어야 할까요, 밖에 있어야 할까요? 들여쓰기로 어떻게 구분할까요?")),
    reveal("concept",
        text("들여쓰기를 없앤 줄은 반복이 모두 끝난 뒤 한 번 실행돼요. 평균은 total / len(scores) 이고, / 나눗셈은 결과가 소수라서 84.0으로 나와요. print(\"평균:\", 값)처럼 쉼표로 나열하면 사이에 공백 하나가 들어가요.")),
    reveal("code",
        code("""
print("평균:", total / len(scores))
print("최고점:", best)
print("90점 이상:", high, "명")
""")),
    reveal("result",
        code("""
print("평균:", total / len(scores))
print("최고점:", best)
print("90점 이상:", high, "명")
""", run="shared")),
    reveal("explain",
        text("504 ÷ 6 = 84.0이에요. 이제 1~4단계의 확인용 print를 #으로 막으면 출력이 예상과 같아져요."),
        code("""
total = 0
for s in scores:
    total += s
    print("평균:", total / len(scores))
""", run="starter", caption="잘못된 예: 출력 줄을 반복 안에 들여쓴 경우 (6번 출력)")),
)

implement = {"key": "implement", "blocks": [
    text("한 단계씩 열어 보세요. 단계 안의 힌트는 '다음 힌트' 버튼으로 하나씩 열려요."),
], "steps": [step1, step2, step3, step4, step5]}

trace = {"key": "trace", "blocks": [
    table(["회차", "s", "total", "best", "high"], ROWS,
          caption="반복 회차별 변수 변화 (준비 = 반복 전)"),
    text(f"반복이 끝나면 total = {TOTAL}, best = {BEST}, high = {HIGH}예요. 평균은 이때 한 번 계산해서 {TOTAL} ÷ {len(SCORES)} = {TOTAL / len(SCORES)}이에요."),
    text("이 표를 코드로 직접 만들어 볼 수도 있어요. 반복 안에 print를 넣는 것이 반복문을 디버깅하는 가장 쉬운 방법이에요."),
    code("""
total = 0
best = scores[0]
high = 0
for s in scores:
    before = (total, best, high)
    total += s
    if s > best:
        best = s
    if s >= 90:
        high += 1
    print("s =", s, "| 전", before, "→ 후", (total, best, high))
""", run="starter", caption="회차마다 바뀌기 전과 후 출력"),
]}

final_code = code("""
total = 0
best = scores[0]
high = 0
for s in scores:
    total += s
    if s > best:
        best = s
    if s >= 90:
        high += 1

print("평균:", total / len(scores))
print("최고점:", best)
print("90점 이상:", high, "명")
""", run="starter", caption="최종 제출용 (확인용 print를 모두 뺀 상태)")

verify = {"key": "verify", "blocks": [
    final_code,
    text("결과가 맞는지 다른 방법으로 검산해 볼 수 있어요. 문제에서는 sum과 max를 쓰지 말라고 했지만, 제출 코드가 아니라 검산용으로는 써도 좋아요. SQL의 집계 함수와 같은 일을 해요."),
    code("""
print(sum(scores) / len(scores), max(scores), len([s for s in scores if s >= 90]))
""", run="starter", caption="검산용 (제출 코드에는 넣지 않음)"),
    items(
        "출력이 정확히 세 줄인가? 더 많으면 반복 안에 print가 남아 있어요.",
        "평균이 84.0인가? 14.666…처럼 훨씬 작으면 total = 0 이 반복 안에 있어서 마지막 점수 88만 남은 거예요.",
        "최고점이 97인가? 88이면 best 갱신이 빠졌거나 마지막 값만 담고 있어요.",
        "'90점 이상: 2 명'처럼 숫자 앞뒤에 공백이 하나씩 있는가?",
    ),
]}

basic_solution = code("""
scores = [78, 92, 85, 64, 97, 88]

total = 0          # 합계
best = scores[0]   # 지금까지의 최고점
high = 0           # 90점 이상 인원

for s in scores:
    total += s
    if s > best:
        best = s
    if s >= 90:
        high += 1

average = total / len(scores)
print("평균:", average)
print("최고점:", best)
print("90점 이상:", high, "명")
""", run="fresh", caption="기본 코드: 변수 준비 → 반복 → 반복 뒤 계산")

short_solution = code("""
scores = [78, 92, 85, 64, 97, 88]

total, best, high = 0, scores[0], 0
for s in scores:
    total += s
    best = s if s > best else best
    high += s >= 90          # True는 1, False는 0으로 더해져요

print("평균:", total / len(scores))
print("최고점:", best)
print("90점 이상:", high, "명")
""", run="fresh", caption="간결한 코드: 한 줄 조건식과 True/False 더하기")

solution = {"key": "solution", "title": "08. 전체 정답 코드 (직접 풀어 본 뒤 여세요)", "blocks": [
    basic_solution, short_solution,
    table(["", "기본 코드", "간결한 코드"], [
        ["장점", "회차마다 무엇이 바뀌는지 읽기 쉬워요", "짧아요"],
        ["단점", "줄이 많아요", "high += s >= 90 처럼 True를 1로 더하는 동작을 알아야 읽혀요"],
        ["추천", "처음 익힐 때", "기본 코드가 익숙해진 뒤 읽기 연습용"],
    ]),
]}

summary = {"key": "summary", "blocks": [
    table(["문법", "사용 목적", "기본 사용법", "돌려주는 값", "주의사항"], [
        ["for … in …:", "값을 하나씩 꺼내 반복", "for s in scores:", "없음", "콜론, 아래 줄 공백 4칸"],
        ["누적 변수", "반복하며 값을 모음", "total = 0 (반복 전)", "-", "시작값은 반복 밖에서 한 번"],
        ["+=", "더해서 다시 담기", "total += s", "없음", "변수가 먼저 만들어져 있어야 함"],
        ["최고값 갱신", "가장 큰 값 기억", "if s > best: best = s", "-", "시작값은 첫 값 scores[0]"],
        ["개수 세기", "조건에 맞는 수", "if s >= 90: high += 1", "-", "다른 조건과 elif로 잇지 않기"],
        ["len", "값의 개수", "len(scores)", "int", "-"],
        ["/", "나눗셈", "total / len(scores)", "float", "// 는 몫만(정수)"],
    ]),
]}

practice = {"key": "practice", "blocks": [
    items(
        "best = 0 으로 시작해도 이 문제는 맞아요. 어떤 점수 목록이면 틀릴까요?",
        "평균 계산 줄을 반복 안에 넣으면 출력은 어떻게 바뀔까요? 06의 표로 마지막 값까지 예상해 보세요.",
        "최저점(worst)도 함께 구하려면 어떤 줄을 추가해야 할까요?",
    ),
    table(["수준", "응용문제"], [
        ["기초", "scores에 100을 하나 추가하면 세 결과가 어떻게 바뀔지 먼저 계산하고 실행해 확인해 보세요."],
        ["중간", "최저점과 60점 미만 인원도 같은 반복 안에서 함께 구해 보세요."],
        ["심화", "점수가 하나도 없는 빈 리스트가 들어오면 어디서 오류가 날까요? 오류 없이 '점수 없음'을 출력하도록 고쳐 보세요."],
    ]),
    code("""
scores = [78, 92, 85, 64, 97, 88, 100]
total, best, high = 0, scores[0], 0
for s in scores:
    total += s
    if s > best:
        best = s
    if s >= 90:
        high += 1
print(round(total / len(scores), 2), best, high)
""", run="fresh", caption="기초 응용 확인용"),
]}


if __name__ == "__main__":
    build_and_save(
        PROBLEM_ID, ["loops"],
        [analysis, concepts, inspect, plan, implement, trace, verify, solution, summary, practice],
        must_match_expected=[final_code, basic_solution, short_solution],
        verified_with="Python 3.13 (사이트 실행기 Pyodide 0.29.3과 같은 버전)에서 실행해 확인했어요.",
    )
