"""함수 시범 문제 '기본값으로 인사말 만들기'(1.4.2-basic-01)의 단계 학습 도움을 만듭니다.

  python tools/study_guide/build_1.4.2-basic-01.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blocks import build_and_save, code, items, note, reveal, step, table, text  # noqa: E402

PROBLEM_ID = "1.4.2-basic-01"

analysis = {"key": "analysis", "blocks": [
    text("시작 코드에 함수의 뼈대와 호출 두 줄이 이미 있어요. 할 일은 함수 안의 pass 한 줄을 '이름과 인사말을 합친 문장을 돌려주는 코드'로 바꾸는 것뿐이에요. 호출하는 두 줄은 고치지 않아요."),
    table(["", "내용"], [
        ["함수 이름", "greet"],
        ["매개변수", "name(꼭 받아야 함), greeting(안 주면 '안녕하세요')"],
        ["돌려줄 값", "'인사말, 이름님' 모양의 문자열"],
        ["호출 1", "greet('민수') → 인사말을 생략해 기본값 사용"],
        ["호출 2", "greet('지은', '반가워요') → 인사말을 직접 전달"],
        ["출력", "두 호출 결과를 print가 한 줄씩 출력"],
    ], caption="요구사항 정리"),
    code("안녕하세요, 민수님\n반가워요, 지은님", language="text", caption="문제에서 요구한 최종 출력"),
    text("출력 모양을 자세히 보면 인사말 뒤에 쉼표와 공백 하나, 이름 뒤에 '님'이 붙어요. 이 모양을 함수 안에서 만들어 돌려줘야 해요."),
]}

concepts = {"key": "concepts", "blocks": [
    text("함수는 '호출 → 인수 전달 → 매개변수에 연결 → 함수 안 처리 → return → 호출한 자리에서 반환값 사용' 순서로 움직여요. 이 문제는 이 흐름 전체를 한 번씩 거쳐요."),
    code("""
greet('지은', '반가워요')          ← 호출, 인수 두 개
        ↓
name = '지은', greeting = '반가워요'   ← 매개변수에 순서대로 연결
        ↓
함수 안에서 문장 만들기
        ↓
return '반가워요, 지은님'          ← 호출한 자리로 값을 돌려줌
        ↓
print(…)가 돌려받은 값을 출력
""", language="text", caption="함수 호출 흐름"),
    table(["구분", "뜻", "이 문제에서"], [
        ["함수 정의", "def로 함수를 만들어 두는 것. 이때는 실행되지 않음", "def greet(name, greeting='안녕하세요'):"],
        ["함수 실행(호출)", "함수 이름 뒤에 괄호를 붙여 실제로 실행", "greet('민수')"],
        ["매개변수", "함수 정의의 괄호 안 이름", "name, greeting"],
        ["인수", "호출할 때 괄호 안에 넣는 값", "'민수', '지은', '반가워요'"],
        ["기본값", "인수를 생략하면 쓰는 값", "greeting='안녕하세요'"],
        ["return", "값을 호출한 자리로 돌려주고 함수를 끝냄", "return 문장"],
        ["print", "화면에 보여 줄 뿐, 값을 돌려주지 않음", "함수 밖의 print"],
    ]),
    text("SQL의 함수와 비교하면 기본값이 익숙할 거예요. ROUND(3.14159)는 소수 자리 인수를 생략해서 기본값 0을 쓰고, ROUND(3.14159, 2)는 2를 직접 줘요. Python의 round도 같아요."),
    code("""
print(round(3.14159))      # 두 번째 인수 생략 → 기본값
print(round(3.14159, 2))   # 직접 전달
""", run="fresh", caption="기본값이 있는 내장 함수"),
]}

inspect = {"key": "inspect", "title": "03. 시작 코드를 그대로 실행해 보기 (0단계)", "blocks": [
    text("아무것도 고치지 않고 먼저 실행해 보세요. 지금 상태를 알아야 무엇을 바꿀지 정할 수 있어요."),
    code("""
def greet(name, greeting='안녕하세요'):
    pass

print(greet('민수'))
print(greet('지은', '반가워요'))
""", run="fresh", caption="시작 코드 그대로"),
    text("오류 없이 None이 두 번 나와요. 함수는 호출됐지만 pass는 아무 일도 하지 않고, return이 없는 함수는 자동으로 None을 돌려주기 때문이에요. print는 돌려받은 None을 그대로 출력했어요."),
    code("print(type(greet('민수')))", run="shared", caption="돌려받은 값의 자료형"),
    text("None은 '값이 없음'을 뜻하는 Python의 값이에요. SQL의 NULL과 비슷한 자리라고 생각하면 돼요. 목표는 이 None 자리에 문자열이 돌아오게 하는 것이에요."),
]}

plan = {"key": "plan", "blocks": [
    items(
        "함수 안에서 name과 greeting에 어떤 값이 들어왔는지 확인한다.",
        "greeting, 쉼표와 공백, name, '님'을 이어 한 문장을 만든다.",
        "그 문장을 return으로 돌려준다.",
        "두 호출의 결과가 예상 출력과 같은지 확인하고, 확인용 print를 지운다.",
        ordered=True,
    ),
]}

step1 = step("1단계. 매개변수에 들어온 값 확인하기", [],
    reveal("think",
        text("greet('민수')는 인수를 하나만 넘겨요. 함수 안에서 name과 greeting에는 각각 무엇이 들어 있을까요? 직접 출력해서 확인하려면 어디에 print를 넣으면 될까요?")),
    reveal("concept",
        text("인수는 왼쪽부터 순서대로 매개변수에 연결돼요. 인수가 모자라면 기본값이 있는 매개변수는 기본값을 써요. 함수 안에 print를 잠깐 넣으면 연결된 값을 볼 수 있어요.")),
    reveal("code",
        code("""
def greet(name, greeting='안녕하세요'):
    print("name =", name, "/ greeting =", greeting)   # 확인용

greet('민수')
greet('지은', '반가워요')
""")),
    reveal("result",
        code("""
def greet(name, greeting='안녕하세요'):
    print("name =", name, "/ greeting =", greeting)   # 확인용

greet('민수')
greet('지은', '반가워요')
""", run="shared")),
    reveal("explain",
        text("첫 호출은 greeting을 주지 않아 기본값 '안녕하세요'가, 둘째 호출은 넘겨준 '반가워요'가 들어갔어요. 확인이 끝났으니 이 print는 다음 단계에서 지워요."),
        text("인수 순서를 바꾸면 어떻게 될까요? 인사말만 넘기면 그 값이 첫 매개변수 name에 들어가요."),
        code("greet('반가워요')", run="shared", caption="잘못된 예: 인사말만 넘긴 경우")),
)

step2 = step("2단계. 인사말 문장 만들기", [r"f[\"'].*\{", r"\+\s*[\"']님", r"\.format\s*\("],
    reveal("think",
        text("'안녕하세요, 민수님'은 greeting, 쉼표와 공백, name, '님' 네 조각이에요. 변수 값과 글자를 이어 붙이는 방법에는 무엇이 있을까요?")),
    reveal("concept",
        text("f-string은 따옴표 앞에 f를 붙이고, 중괄호 {} 안에 변수 이름을 넣으면 그 자리에 값이 들어가는 문자열이에요. f'{greeting}, {name}님'처럼 써요. 문자열을 + 로 이어 greeting + ', ' + name + '님' 으로 써도 결과는 같아요."),
        text("SQL의 CONCAT(greeting, ', ', name, '님')과 같은 일을 해요.")),
    reveal("compare",
        code("SELECT CONCAT('안녕하세요', ', ', '민수', '님');", language="sql")),
    reveal("code",
        code("""
def greet(name, greeting='안녕하세요'):
    message = f'{greeting}, {name}님'
    print(message)          # 확인용

greet('민수')
""")),
    reveal("result",
        code("""
def greet(name, greeting='안녕하세요'):
    message = f'{greeting}, {name}님'
    print(message)          # 확인용

greet('민수')
""", run="shared")),
    reveal("explain",
        text("문장은 맞게 만들어졌어요. 하지만 아직 함수가 값을 돌려주지 않아서, 문제의 print(greet('민수'))로 실행하면 문장 아래에 None이 함께 나와요. 다음 단계에서 이것을 해결해요."),
        code("print(greet('민수'))", run="shared", caption="지금 상태로 문제의 호출을 실행하면"),
        note("f를 빠뜨려 '{greeting}, {name}님'이라고 쓰면 중괄호와 변수 이름이 글자 그대로 출력돼요.", tone="warn")),
)

step3 = step("3단계. return으로 돌려주기", [r"(?m)^\s+return\b"],
    reveal("think",
        text("함수 밖의 print가 문장을 출력하려면, 함수가 문장을 '출력'해야 할까요, '돌려줘야' 할까요? 2단계에서 None이 함께 나온 이유를 떠올려 보세요.")),
    reveal("concept",
        text("return 값은 그 값을 호출한 자리로 돌려주고 함수를 끝내요. print(greet('민수'))에서 greet('민수') 자리가 돌려받은 문자열로 바뀐 뒤 print가 그것을 출력해요. 함수 안에서 print만 하면 화면에는 보이지만 돌려주는 값은 None이에요.")),
    reveal("code",
        code("""
def greet(name, greeting='안녕하세요'):
    return f'{greeting}, {name}님'

print(greet('민수'))
print(greet('지은', '반가워요'))
""")),
    reveal("result",
        code("""
def greet(name, greeting='안녕하세요'):
    return f'{greeting}, {name}님'

print(greet('민수'))
print(greet('지은', '반가워요'))
""", run="shared")),
    reveal("explain",
        text("예상 출력과 같아요. pass와 확인용 print는 지우고 return 한 줄만 남겼어요. 함수 안 처리가 한 줄뿐이라 message 변수 없이 바로 돌려줘도 돼요."),
        text("돌려받은 값은 다른 곳에도 쓸 수 있어요. 이것이 print 대신 return을 쓰는 이유예요."),
        code("""
result = greet('민수')
print(len(result), result + '!')
""", run="shared", caption="반환값을 변수에 담아 다시 쓰기")),
)

step4 = step("4단계. 기본값 규칙 확인하기", [],
    reveal("think",
        text("기본값이 있는 매개변수를 앞에 두고 없는 매개변수를 뒤에 둘 수 있을까요? 인수 순서를 신경 쓰지 않고 넘기는 방법도 있을까요?")),
    reveal("concept",
        text("기본값이 있는 매개변수는 기본값이 없는 매개변수보다 뒤에 와야 해요. 순서를 바꾸면 함수를 만들 때 바로 SyntaxError가 나요. 호출할 때 greeting='반가워요'처럼 이름을 붙이면(키워드 인수) 순서와 상관없이 그 매개변수에 들어가요.")),
    reveal("result",
        code("""
try:
    compile("def greet(greeting='안녕하세요', name):\\n    pass", "<예시>", "exec")
except SyntaxError as error:
    print("SyntaxError:", error.msg)
""", run="fresh", caption="기본값이 있는 매개변수를 앞에 둔 경우"),
        code("print(greet(greeting='반가워요', name='지은'))", run="shared", caption="키워드 인수로 순서 바꿔 전달")),
    reveal("explain",
        text("키워드 인수는 SQL의 INSERT INTO t (열 이름…) VALUES (…)처럼 이름으로 짝을 맞추는 방식이라, 순서를 잘못 넣는 실수를 줄여 줘요.")),
)

implement = {"key": "implement", "blocks": [
    text("한 단계씩 열어 보세요. 단계 안의 힌트는 '다음 힌트' 버튼으로 하나씩 열려요."),
], "steps": [step1, step2, step3, step4]}

trace = {"key": "trace", "blocks": [
    table(["호출", "name", "greeting", "함수 안에서 만든 값", "돌려준 값", "print 출력"], [
        ["greet('민수')", "'민수'", "'안녕하세요' (기본값)", "'안녕하세요, 민수님'", "'안녕하세요, 민수님'", "안녕하세요, 민수님"],
        ["greet('지은', '반가워요')", "'지은'", "'반가워요'", "'반가워요, 지은님'", "'반가워요, 지은님'", "반가워요, 지은님"],
        ["(return 없이 print만 한 경우)", "'민수'", "'안녕하세요'", "'안녕하세요, 민수님'", "None", "문장 출력 뒤 None"],
    ], caption="호출마다 매개변수와 반환값"),
    text("함수를 정의하는 def 블록은 읽어 두기만 하고, 호출될 때마다 처음부터 실행돼요. 매개변수 name과 greeting은 호출할 때마다 새로 만들어지고 함수가 끝나면 사라져요(지역변수). 그래서 함수 밖에서 name을 출력하면 오류가 나요."),
    code("""
def greet(name, greeting='안녕하세요'):
    return f'{greeting}, {name}님'

greet('민수')
try:
    print(name)
except NameError as error:
    print("NameError:", error)
""", run="fresh", caption="매개변수는 함수 밖에서 쓸 수 없어요"),
]}

final_code = code("""
def greet(name, greeting='안녕하세요'):
    return f'{greeting}, {name}님'

print(greet('민수'))
print(greet('지은', '반가워요'))
""", run="fresh", caption="최종 제출용")

verify = {"key": "verify", "blocks": [
    final_code,
    items(
        "None이 출력되는가? return이 빠졌거나 함수 안에서 print만 하고 있어요.",
        "'{greeting}, {name}님'이 글자 그대로 나오는가? 따옴표 앞의 f를 확인해요.",
        "'안녕하세요,민수님'처럼 공백이 없는가? 쉼표 뒤 공백을 확인해요.",
        "호출하는 두 줄은 시작 코드 그대로인가? 문제는 함수 안만 고치는 거예요.",
    ),
]}

basic_solution = code("""
def greet(name, greeting='안녕하세요'):
    message = f'{greeting}, {name}님'
    return message

print(greet('민수'))
print(greet('지은', '반가워요'))
""", run="fresh", caption="기본 코드: 만든 문장을 변수에 담아 돌려주기")

short_solution = code("""
def greet(name, greeting='안녕하세요'):
    return f'{greeting}, {name}님'

print(greet('민수'))
print(greet('지은', '반가워요'))
""", run="fresh", caption="간결한 코드: 바로 돌려주기")

plus_solution = code("""
def greet(name, greeting='안녕하세요'):
    return greeting + ', ' + name + '님'

print(greet('민수'))
print(greet('지은', '반가워요'))
""", run="fresh", caption="다른 방법: 문자열 + 로 잇기")

solution = {"key": "solution", "title": "08. 전체 정답 코드 (직접 풀어 본 뒤 여세요)", "blocks": [
    basic_solution, short_solution, plus_solution,
    table(["", "장점", "주의"], [
        ["변수에 담기", "돌려주기 전에 print로 확인하기 쉬워요", "줄이 하나 늘어요"],
        ["바로 돌려주기", "짧고 읽기 쉬워요", "-"],
        ["+ 로 잇기", "f-string을 몰라도 쓸 수 있어요", "숫자를 이으려면 str()로 바꿔야 해요"],
    ]),
]}

summary = {"key": "summary", "blocks": [
    table(["문법", "사용 목적", "기본 사용법", "돌려주는 값", "주의사항", "SQL"], [
        ["def", "함수 정의", "def greet(name, greeting='안녕하세요'):", "-", "정의만으로는 실행 안 됨", "CREATE FUNCTION"],
        ["기본값", "인수 생략 허용", "greeting='안녕하세요'", "-", "기본값 없는 매개변수 뒤에", "ROUND(x)의 생략된 자리수"],
        ["키워드 인수", "이름으로 전달", "greet(greeting='반가워요', name='지은')", "-", "이름 철자가 매개변수와 같아야 함", "INSERT의 열 이름 지정"],
        ["f-string", "값을 넣은 문자열", "f'{greeting}, {name}님'", "str", "따옴표 앞 f", "CONCAT"],
        ["return", "값 돌려주기", "return 값", "그 값", "없으면 None", "RETURN"],
        ["print", "화면 출력", "print(값)", "None", "돌려주는 값이 아님", "-"],
    ]),
]}

practice = {"key": "practice", "blocks": [
    items(
        "return 대신 print를 쓰면 print(greet('민수'))는 몇 줄을 출력할까요? 06의 표 셋째 줄로 설명해 보세요.",
        "greet() 처럼 인수 없이 부르면 어떤 오류가 날까요? 왜 그럴까요?",
        "greeting의 기본값을 '반가워요'로 바꾸면 두 호출의 출력은 각각 어떻게 될까요?",
    ),
    table(["수준", "응용문제"], [
        ["기초", "세 번째 매개변수 mark(기본값 '님')를 추가해 greet('민수', mark='씨')가 '안녕하세요, 민수씨'를 돌려주게 해 보세요."],
        ["중간", "이름 목록 ['민수', '지은', '준호']를 for로 돌며 greet을 불러 세 줄을 출력해 보세요."],
        ["심화", "name이 빈 문자열이면 '이름을 입력해 주세요'를 돌려주도록 함수 안에 조건을 추가해 보세요."],
    ]),
    code("""
def greet(name, greeting='안녕하세요', mark='님'):
    return f'{greeting}, {name}{mark}'

print(greet('민수', mark='씨'))
print(greet('지은', '반가워요'))
""", run="fresh", caption="기초 응용 확인용"),
]}


if __name__ == "__main__":
    build_and_save(
        PROBLEM_ID, ["functions"],
        [analysis, concepts, inspect, plan, implement, trace, verify, solution, summary, practice],
        must_match_expected=[final_code, basic_solution, short_solution, plus_solution],
        verified_with="Python 3.13 (사이트 실행기 Pyodide 0.29.3과 같은 버전)에서 실행해 확인했어요.",
    )
