"""조건문 시범 문제 '윤년 판별하기'(1.2.3-book-02-14)의 단계 학습 도움을 만듭니다.

  python tools/study_guide/build_1.2.3-book-02-14.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blocks import build_and_save, code, items, note, reveal, step, table, text  # noqa: E402

PROBLEM_ID = "1.2.3-book-02-14"


def judgment_row(year):
    """조건 판단표 한 줄. and·or가 뒤쪽을 검사하지 않는 칸은 '검사 안 함'으로 적어요."""
    by4 = year % 4 == 0
    not100 = (year % 100 != 0) if by4 else None
    a = by4 and not100
    by400 = None if a else year % 400 == 0
    leap = a or by400
    show = lambda value: "검사 안 함" if value is None else str(value)
    return [str(year), show(by4), show(not100), str(bool(a)), show(by400), "윤년" if leap else "윤년 아님"]


YEARS = [2024, 2023, 1900, 2000]

analysis = {"key": "analysis", "blocks": [
    text("문제의 규칙 문장을 조건 두 개로 나눠 읽어 보세요. '4로 나누어떨어지고 100으로 나누어떨어지지 않으면'이 하나, '400으로 나누어떨어지면'이 또 하나예요. 둘 중 하나만 맞아도 윤년이에요."),
    table(["", "내용"], [
        ["주어진 값", "year = 2024 (정수)"],
        ["조건 가", "4로 나누어떨어진다 그리고 100으로 나누어떨어지지 않는다"],
        ["조건 나", "400으로 나누어떨어진다"],
        ["판단", "가 또는 나이면 윤년"],
        ["출력", "윤년이면 '2024 년은 윤년입니다.', 아니면 '2023 년은 윤년이 아닙니다.' 모양"],
    ], caption="요구사항 정리"),
    text("작은 작업으로 나누면 '나누어떨어짐을 식으로 쓰기 → 조건 가 → 조건 나와 묶기 → if/else로 출력 → 다른 연도로 확인' 순서예요. 출력 문장에서 연도와 '년은' 사이에 공백이 하나 있다는 점도 확인해 두세요."),
]}

concepts = {"key": "concepts", "blocks": [
    table(["개념", "뜻", "SQL에서 익숙한 것"], [
        ["%", "나눈 나머지. 2024 % 4 는 0", "MOD(2024, 4), MariaDB는 2024 % 4 도 됨"],
        ["==, !=", "같다, 다르다. 결과는 True 또는 False", "=, <> (Python에서 = 하나는 값을 넣는 대입)"],
        ["and, or", "둘 다 참, 하나라도 참", "AND, OR (AND를 OR보다 먼저 계산하는 것도 같음)"],
        ["if / elif / else", "조건에 따라 실행할 줄을 고름", "CASE WHEN … THEN … ELSE … END"],
        ["True, False", "참·거짓 값(bool 자료형)", "조건식의 결과"],
    ]),
    text("Python의 조건식은 그 자체로 값이에요. year % 4 == 0 을 실행하면 True나 False가 나오고, 이 값을 변수에 담아 둘 수도 있어요. 조건을 한 번에 길게 쓰지 말고 이렇게 나눠 담아 확인하면 틀린 곳을 찾기 쉬워요."),
    code("""
print(10 % 3)        # 나머지
print(10 % 3 == 1)   # 비교 결과는 True/False
print(type(10 % 3 == 1))
""", run="fresh", caption="나머지와 비교 결과 확인"),
    text("and는 앞쪽이 False면 뒤쪽을 검사하지 않고 바로 False, or는 앞쪽이 True면 뒤쪽을 검사하지 않고 바로 True예요. 06의 판단표에서 '검사 안 함' 칸이 이 때문에 생겨요."),
]}

inspect = {"key": "inspect", "title": "03. 주어진 값과 현재 상태 확인 (0단계)", "blocks": [
    text("시작 코드에는 year 하나만 있어요. 값과 자료형을 먼저 확인해요. 문자열 '2024'였다면 % 계산이 숫자 나머지가 아니라 오류나 다른 동작이 되기 때문이에요."),
    code("""
print(year)
print(type(year))
""", run="shared"),
    text("정수(int)이므로 바로 나머지를 계산할 수 있어요. 문제에서 input()을 쓰지 않은 것은 사이트 실행기가 입력을 받지 못하기 때문이에요. 집에서 input()으로 받는다면 int(input())처럼 정수로 바꿔야 해요."),
]}

plan = {"key": "plan", "blocks": [
    items(
        "year가 4, 100, 400으로 나누어떨어지는지 각각 True/False로 확인한다.",
        "조건 가(4로 나누어떨어지고 100으로는 아님)를 만든다.",
        "조건 나(400으로 나누어떨어짐)를 만들고, 가 또는 나로 묶는다.",
        "결과가 참이면 윤년 문장, 아니면 윤년이 아니라는 문장을 출력한다.",
        "year를 2023, 1900, 2000으로 바꿔 규칙의 경계에서도 맞는지 확인한다.",
        ordered=True,
    ),
    note("조건이 여러 개 얽힌 문제는 조건마다 True/False를 따로 출력해 보고, 그다음에 묶는 순서로 쓰면 실수가 줄어요."),
]}

step1 = step("1단계. '나누어떨어진다'를 식으로 쓰기", [r"%\s*4\b"],
    reveal("think",
        text("'4로 나누어떨어진다'를 숫자 계산으로 바꾸면 무엇일까요? 나누었을 때 무엇이 0이면 될까요?")),
    reveal("concept",
        text("% 는 나눈 나머지를 돌려줘요. 나머지가 0이면 나누어떨어진 것이므로 year % 4 == 0 이 '4로 나누어떨어진다'예요. == 은 비교라서 결과로 True나 False를 돌려줘요.")),
    reveal("compare",
        code("SELECT 2024 % 4 = 0, MOD(2024, 100) = 0;   -- MariaDB에서는 참이 1, 거짓이 0", language="sql")),
    reveal("code",
        code("""
print(year % 4, year % 100, year % 400)
print(year % 4 == 0, year % 100 == 0, year % 400 == 0)
""")),
    reveal("predict",
        text("2024를 4, 100, 400으로 나눈 나머지는 각각 얼마일까요? 손으로 먼저 계산해 보세요.")),
    reveal("result",
        code("""
print(year % 4, year % 100, year % 400)
print(year % 4 == 0, year % 100 == 0, year % 400 == 0)
""", run="shared")),
    reveal("explain",
        text("2024는 4로 나누어떨어지고(나머지 0) 100과 400으로는 나누어떨어지지 않아요(나머지 24). 그래서 True, False, False예요."),
        note("if year % 4 = 0: 처럼 = 하나를 쓰면 문법 오류(SyntaxError)가 나요. 비교는 == 두 개예요. SQL의 = 비교와 헷갈리기 쉬운 곳이에요.", tone="warn")),
)

step2 = step("2단계. 조건 가 만들기 (and)", [r"%\s*100\s*!=\s*0", r"\band\b"],
    reveal("think",
        text("'4로 나누어떨어지고 100으로는 나누어떨어지지 않는다'는 두 조건이 모두 맞아야 해요. 두 조건을 '그리고'로 잇는 연산자는 무엇일까요? '나누어떨어지지 않는다'는 어떻게 쓸까요?")),
    reveal("concept",
        text("and는 양쪽이 모두 True일 때만 True예요. '나누어떨어지지 않는다'는 나머지가 0이 아니라는 뜻이니 year % 100 != 0 이에요. 결과를 cond_a 같은 변수에 담아 두면 다음 단계에서 다시 쓸 수 있어요.")),
    reveal("code",
        code("""
cond_a = year % 4 == 0 and year % 100 != 0
print(cond_a)
""")),
    reveal("result",
        code("""
cond_a = year % 4 == 0 and year % 100 != 0
print(cond_a)
""", run="shared")),
    reveal("explain",
        text("2024는 4로 나누어떨어지고(True) 100으로는 나누어떨어지지 않으니(True) 조건 가는 True예요. 1900이라면 100으로 나누어떨어져서 조건 가가 False가 돼요.")),
)

step3 = step("3단계. 조건 나와 or로 묶기", [r"\bor\b"],
    reveal("think",
        text("조건 가와 조건 나 중 하나만 맞아도 윤년이에요. 두 조건을 '또는'으로 묶을 때, 괄호가 없어도 순서가 맞게 계산될까요? SQL에서 AND와 OR가 섞이면 어떻게 계산했는지 떠올려 보세요.")),
    reveal("concept",
        text("or는 둘 중 하나라도 True면 True예요. Python도 SQL처럼 and를 or보다 먼저 계산해서, a and b or c 는 (a and b) or c 로 계산돼요. 그래도 읽는 사람을 위해 괄호를 쓰는 편이 좋아요.")),
    reveal("compare",
        code("""
SELECT year,
       (year % 4 = 0 AND year % 100 <> 0) OR year % 400 = 0 AS is_leap
FROM years;
""", language="sql")),
    reveal("code",
        code("""
cond_b = year % 400 == 0
is_leap = cond_a or cond_b
print(cond_b, is_leap)
""")),
    reveal("result",
        code("""
cond_b = year % 400 == 0
is_leap = cond_a or cond_b
print(cond_b, is_leap)
""", run="shared")),
    reveal("explain",
        text("조건 나는 False지만 조건 가가 True라서 is_leap은 True예요. or는 앞쪽이 이미 True면 뒤쪽 결과와 상관없이 True예요."),
        text("한 줄로 쓰면 아래와 같아요. 변수로 나눈 것과 결과가 같은지 비교해 보세요."),
        code("print((year % 4 == 0 and year % 100 != 0) or year % 400 == 0)", run="isolated", caption="한 줄로 쓰기")),
)

step4 = step("4단계. if/else로 문장 출력하기", [r"(?m)^\s*if\b"],
    reveal("think",
        text("지금은 True/False만 알고 있어요. 이 값에 따라 두 문장 중 하나만 출력하려면 무엇이 필요할까요? 출력 문장의 '2024 년은'처럼 숫자와 글자 사이 공백은 어떻게 만들까요?")),
    reveal("concept",
        text("if 조건: 아래 들여쓴 줄은 조건이 True일 때만, else: 아래 들여쓴 줄은 False일 때만 실행돼요. 줄 끝 콜론(:)과 공백 4칸 들여쓰기가 블록을 정해요."),
        text("print(year, \"년은 윤년입니다.\")처럼 쉼표로 값을 나열하면 사이에 공백 하나가 들어가요. 예상 출력의 '2024 년은'이 이렇게 만들어져요.")),
    reveal("compare",
        code("SELECT CASE WHEN 조건 THEN '윤년입니다.' ELSE '윤년이 아닙니다.' END;", language="sql")),
    reveal("code",
        code("""
if is_leap:
    print(year, "년은 윤년입니다.")
else:
    print(year, "년은 윤년이 아닙니다.")
""")),
    reveal("result",
        code("""
if is_leap:
    print(year, "년은 윤년입니다.")
else:
    print(year, "년은 윤년이 아닙니다.")
""", run="shared")),
    reveal("explain",
        text("is_leap이 True라서 if 아래 줄만 실행됐어요. if is_leap == True: 라고 써도 되지만, is_leap이 이미 True/False라서 if is_leap: 으로 충분해요."),
        note("1~3단계에서 넣은 확인용 print가 남아 있으면 출력이 여러 줄이 되어 예상 출력과 달라져요. 제출 전에는 #으로 막으세요.", tone="warn")),
)

step5 = step("5단계. 경계값으로 규칙 확인하기", [],
    reveal("think",
        text("2024 하나만 맞는다고 규칙 전체가 맞을까요? 규칙이 갈리는 연도는 어떤 것일까요? 4로만, 100으로까지, 400으로까지 나누어떨어지는 연도를 하나씩 떠올려 보세요.")),
    reveal("concept",
        text("경계값 확인은 조건이 바뀌는 지점의 값을 넣어 보는 방법이에요. 이 문제에서는 2023(4로 안 나눠짐), 1900(100으로 나눠짐), 2000(400으로 나눠짐)이 경계예요. 시작 코드의 year = 2024 를 바꿔 다시 실행해 보세요.")),
    reveal("predict",
        text("2023, 1900, 2000은 각각 윤년일까요? 06의 판단표를 보기 전에 먼저 답해 보세요.")),
    reveal("result",
        code("""
for year in [2023, 1900, 2000]:
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        print(year, "년은 윤년입니다.")
    else:
        print(year, "년은 윤년이 아닙니다.")
""", run="fresh", caption="세 연도를 한 번에 확인(반복문은 1.3에서 배워요. 지금은 year 값을 하나씩 바꿔 실행해도 돼요)")),
    reveal("explain",
        text("1900은 4로도 100으로도 나누어떨어지지만 400으로는 안 되어 윤년이 아니에요. 2000은 400으로 나누어떨어져서 윤년이에요. 이 두 해가 맞으면 규칙을 제대로 옮긴 거예요."),
        text("조건 순서를 잘못 쓰면 1900에서 틀려요. 4로 나누어떨어지는지를 elif 맨 앞에 두면 100 검사까지 가지 않아요."),
        code("""
year = 1900
if year % 4 == 0:
    print(year, "년은 윤년입니다.")
elif year % 100 == 0:
    print(year, "년은 윤년이 아닙니다.")
else:
    print(year, "년은 윤년이 아닙니다.")
""", run="fresh", caption="잘못된 예: 넓은 조건을 먼저 검사한 경우")),
)

implement = {"key": "implement", "blocks": [
    text("한 단계씩 열어 보세요. 단계 안의 힌트는 '다음 힌트' 버튼으로 하나씩 열려요."),
], "steps": [step1, step2, step3, step4, step5]}

trace = {"key": "trace", "blocks": [
    table(
        ["year", "% 4 == 0", "% 100 != 0", "조건 가", "% 400 == 0", "결과"],
        [judgment_row(year) for year in YEARS],
        caption="조건 판단표 ('검사 안 함'은 and·or가 앞쪽만 보고 결론을 낸 칸)",
    ),
    text("2023은 첫 칸이 False라 and 뒤쪽을 보지 않고 조건 가가 False가 돼요. 2024는 조건 가가 True라서 or 뒤쪽(400)을 보지 않고 바로 윤년이에요. 1900은 400까지 검사하고 나서야 윤년이 아님이 정해져요."),
    text("if/elif로 바꿔 쓰면 판단 순서가 그대로 코드 순서가 돼요. 좁은 조건(400)부터 넓은 조건(4) 순으로 검사해야 해요."),
    code("""
for year in [2024, 2023, 1900, 2000]:
    if year % 400 == 0:
        step_name = "400으로 나눠짐 → 윤년"
    elif year % 100 == 0:
        step_name = "100으로 나눠짐 → 윤년 아님"
    elif year % 4 == 0:
        step_name = "4로 나눠짐 → 윤년"
    else:
        step_name = "어느 것도 아님 → 윤년 아님"
    print(year, step_name)
""", run="fresh", caption="연도마다 어느 줄에서 결론이 났는지"),
]}

final_code = code("""
if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
    print(year, "년은 윤년입니다.")
else:
    print(year, "년은 윤년이 아닙니다.")
""", run="starter", caption="최종 제출용 (시작 코드의 year = 2024 아래에)")

verify = {"key": "verify", "blocks": [
    final_code,
    items(
        "출력이 한 줄인가? 여러 줄이면 확인용 print를 막았는지 봐요.",
        "'2024 년은 윤년입니다.'와 공백·마침표까지 같은가?",
        "year를 1900으로 바꾸면 '윤년이 아닙니다', 2000이면 '윤년입니다'가 나오는가?",
    ),
]}

basic_solution = code("""
year = 2024  # 입력 대신 값을 정해 둬요

cond_a = year % 4 == 0 and year % 100 != 0   # 4로 나눠지고 100으로는 안 나눠짐
cond_b = year % 400 == 0                      # 400으로 나눠짐
is_leap = cond_a or cond_b

if is_leap:
    print(year, "년은 윤년입니다.")
else:
    print(year, "년은 윤년이 아닙니다.")
""", run="fresh", caption="기본 코드: 조건을 변수로 나눠 담기")

short_solution = code("""
year = 2024  # 입력 대신 값을 정해 둬요

if year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):
    print(year, "년은 윤년입니다.")
else:
    print(year, "년은 윤년이 아닙니다.")
""", run="fresh", caption="간결한 코드: 조건을 한 줄로")

elif_solution = code("""
year = 2024  # 입력 대신 값을 정해 둬요

if year % 400 == 0:
    print(year, "년은 윤년입니다.")
elif year % 100 == 0:
    print(year, "년은 윤년이 아닙니다.")
elif year % 4 == 0:
    print(year, "년은 윤년입니다.")
else:
    print(year, "년은 윤년이 아닙니다.")
""", run="fresh", caption="다른 방법: if/elif로 좁은 조건부터 (SQL의 CASE WHEN 순서와 같은 생각)")

solution = {"key": "solution", "title": "08. 전체 정답 코드 (직접 풀어 본 뒤 여세요)", "blocks": [
    basic_solution, short_solution, elif_solution,
    table(["", "장점", "단점"], [
        ["기본 코드", "조건마다 True/False를 print로 확인하기 쉬워요", "줄이 많아요"],
        ["간결한 코드", "규칙 문장과 모양이 비슷해 짧아요", "틀렸을 때 어느 조건이 문제인지 바로 안 보여요"],
        ["if/elif", "판단 순서가 그대로 보여요", "같은 출력 줄이 반복되고 순서를 틀리기 쉬워요"],
    ]),
]}

summary = {"key": "summary", "blocks": [
    table(["문법", "사용 목적", "기본 사용법", "돌려주는 값", "주의사항", "SQL"], [
        ["%", "나머지", "year % 4", "int", "나누어떨어짐은 == 0과 함께", "MOD, %"],
        ["==, !=", "비교", "year % 100 != 0", "bool", "= 하나는 대입", "=, <>"],
        ["and", "둘 다 참", "a and b", "bool", "앞이 False면 뒤는 검사 안 함", "AND"],
        ["or", "하나라도 참", "a or b", "bool", "and보다 나중에 계산", "OR"],
        ["if/elif/else", "조건에 따라 실행", "if 조건:  (다음 줄 들여쓰기)", "없음", "콜론과 공백 4칸, 좁은 조건 먼저", "CASE WHEN"],
        ["print(a, b)", "값 나열 출력", "print(year, \"년은…\")", "없음", "쉼표 사이에 공백 하나", "-"],
    ]),
]}

practice = {"key": "practice", "blocks": [
    items(
        "괄호를 빼고 year % 4 == 0 and year % 100 != 0 or year % 400 == 0 으로 써도 결과가 같은 이유를 설명할 수 있나요?",
        "if/elif 풀이에서 elif year % 4 == 0 을 맨 위로 올리면 어느 연도가 틀릴까요?",
        "is_leap 변수 없이 풀었다면, 1900이 틀렸을 때 어디부터 확인하겠어요?",
    ),
    table(["수준", "응용문제"], [
        ["기초", "year를 2100, 2400으로 바꾸면 결과가 어떻게 나올지 먼저 예상하고 실행해 확인해 보세요."],
        ["중간", "month(1~12)를 하나 더 두고, 그 달이 며칠인지 출력해 보세요. 2월은 윤년이면 29일이에요."],
        ["심화", "1.2.3의 다른 문제(나이에 따른 입장료)를 조건 판단표로 먼저 정리한 뒤 풀어 보세요."],
    ]),
    code("""
for year in [2100, 2400]:
    print(year, (year % 4 == 0 and year % 100 != 0) or year % 400 == 0)
""", run="fresh", caption="기초 응용 확인용"),
]}


if __name__ == "__main__":
    build_and_save(
        PROBLEM_ID, ["conditions"],
        [analysis, concepts, inspect, plan, implement, trace, verify, solution, summary, practice],
        must_match_expected=[final_code, basic_solution, short_solution, elif_solution],
        verified_with="Python 3.13 (사이트 실행기 Pyodide 0.29.3과 같은 버전)에서 실행해 확인했어요.",
    )
