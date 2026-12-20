"""클래스 시범 문제 '통장 클래스로 입금하기'(1.4.3-basic-01)의 단계 학습 도움을 만듭니다.

  python tools/study_guide/build_1.4.3-basic-01.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blocks import build_and_save, code, items, note, reveal, step, table, text  # noqa: E402

PROBLEM_ID = "1.4.3-basic-01"

# 단계마다 완성되어 가는 클래스 (실행 확인용으로 그때까지 고친 내용만 반영)
CLASS_STEP1 = """
class BankAccount:
    def __init__(self, owner):
        self.owner = owner      # 예금주를 이 객체에 저장
        self.balance = 0        # 잔액은 0에서 시작

    def deposit(self, amount):
        pass

    def show(self):
        pass
"""

CLASS_STEP2 = """
class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount  # 이 객체의 잔액에 더하기

    def show(self):
        pass
"""

CLASS_DONE = """
class BankAccount:
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0

    def deposit(self, amount):
        self.balance += amount

    def show(self):
        return f'{self.owner} 잔액: {self.balance}원'
"""

analysis = {"key": "analysis", "blocks": [
    text("시작 코드에 클래스의 뼈대(메서드 세 개)와 사용하는 코드 네 줄이 있어요. 할 일은 pass 세 개를 채우는 것이에요. 아래 네 줄은 고치지 않아요."),
    table(["메서드", "언제 실행되나", "해야 할 일"], [
        ["__init__(self, owner)", "BankAccount('민수')로 객체를 만들 때 자동으로", "예금주 저장, 잔액 0으로 시작"],
        ["deposit(self, amount)", "account.deposit(5000)을 부를 때", "잔액에 amount 더하기"],
        ["show(self)", "account.show()를 부를 때", "'민수 잔액: 8000원' 문자열 돌려주기"],
    ], caption="요구사항을 메서드별로 나누기"),
    text("5000원과 3000원을 입금하므로 최종 잔액은 8000원이어야 해요. show는 출력하지 않고 문자열을 돌려주고(return), 출력은 맨 아래 print가 해요."),
    code("민수 잔액: 8000원", language="text", caption="문제에서 요구한 최종 출력"),
]}

concepts = {"key": "concepts", "blocks": [
    table(["용어", "뜻", "이 문제에서"], [
        ["클래스", "같은 종류의 대상을 만드는 설계도", "BankAccount"],
        ["객체(인스턴스)", "설계도로 만든 실제 대상 하나", "account = BankAccount('민수')"],
        ["속성", "객체마다 따로 기억하는 값", "self.owner, self.balance"],
        ["메서드", "클래스 안에 정의한 함수. 객체의 속성을 읽고 바꿈", "deposit, show"],
        ["생성자 __init__", "객체를 만들 때 자동으로 한 번 실행되는 메서드", "속성의 시작값을 정함"],
        ["self", "메서드를 부른 그 객체 자신", "account.deposit(5000)에서 self는 account"],
    ]),
    text("SQL에 빗대면 클래스는 테이블 정의, 객체는 행 하나, 속성은 그 행의 열 값과 비슷해요. 입금은 UPDATE account SET balance = balance + 5000 WHERE owner = '민수'와 같은 일을 해요. 다만 클래스는 데이터와 그 데이터를 바꾸는 기능(메서드)을 한 덩어리로 묶는다는 점이 테이블과 달라요."),
    text("self가 가장 낯선 부분이에요. account.deposit(5000)은 실제로는 BankAccount.deposit(account, 5000)처럼 실행돼요. 점(.) 앞의 객체가 첫 번째 매개변수 self로 자동으로 들어가요."),
    code(CLASS_DONE + """
account = BankAccount('민수')
account.deposit(5000)
BankAccount.deposit(account, 3000)   # 위 줄과 같은 동작
print(account.balance)
""", run="fresh", caption="self로 들어가는 것 확인"),
]}

inspect = {"key": "inspect", "title": "03. 시작 코드를 그대로 실행해 보기 (0단계)", "blocks": [
    text("먼저 아무것도 고치지 않고 실행해요. 그리고 만들어진 객체 안에 무엇이 저장되어 있는지 확인해요."),
    code("print(account.show())", run="shared", caption="시작 코드의 마지막 줄 결과"),
    code("print(vars(account))", run="shared", caption="객체에 저장된 속성 보기"),
    text("show()가 아무것도 돌려주지 않아 None이 나왔고, vars(account)가 빈 {}라서 객체 안에 저장된 값이 하나도 없다는 것을 알 수 있어요. 객체는 만들어졌지만 아직 아무것도 기억하지 못하는 상태예요. vars()는 객체의 속성을 딕셔너리로 보여 주는 확인용 함수예요."),
]}

plan = {"key": "plan", "blocks": [
    items(
        "__init__에서 예금주와 잔액 0을 self에 저장한다. (만들 때 기억할 것)",
        "deposit에서 self의 잔액에 amount를 더한다. (상태 바꾸기)",
        "show에서 예금주와 잔액으로 문장을 만들어 돌려준다. (상태 읽기)",
        "객체를 두 개 만들어 잔액이 따로 움직이는지 확인한다.",
        ordered=True,
    ),
    note("메서드 하나를 채울 때마다 print(vars(account))로 객체 안의 값을 확인하면서 진행하세요."),
]}

step1 = step("1단계. 생성자에서 속성 저장하기", [r"self\.owner\s*="],
    reveal("think",
        text("BankAccount('민수')로 만든 객체가 '민수'와 잔액을 기억하려면 어디에 저장해야 할까요? 그냥 owner = owner 라고 쓰면 함수가 끝난 뒤에도 남아 있을까요?")),
    reveal("concept",
        text("생성자 안의 owner는 매개변수라서 __init__이 끝나면 사라져요(1.4.2 함수 시범의 지역변수). 객체에 계속 남기려면 self.owner = owner 처럼 self에 점을 찍어 저장해요. 이렇게 저장한 값이 속성이에요. 잔액은 받지 않고 self.balance = 0 으로 시작해요.")),
    reveal("compare",
        code("""
CREATE TABLE account (owner VARCHAR(20), balance INT DEFAULT 0);
INSERT INTO account (owner) VALUES ('민수');   -- 행을 만들 때 balance는 0
""", language="sql")),
    reveal("code",
        code("""
    def __init__(self, owner):
        self.owner = owner
        self.balance = 0
""", caption="__init__의 pass 자리 (나머지 메서드는 그대로)")),
    reveal("result",
        code(CLASS_STEP1 + """
account = BankAccount('민수')
print(vars(account))
print(account.owner, account.balance)
""", run="shared")),
    reveal("explain",
        text("이제 객체 안에 owner와 balance가 저장됐어요. account.owner처럼 객체 이름 뒤에 점을 찍어 속성을 꺼낼 수 있어요."),
        code("""
class Wrong:
    def __init__(self, owner):
        owner = owner      # self 없이 저장
        balance = 0

w = Wrong('민수')
print(vars(w))
try:
    print(w.balance)
except AttributeError as error:
    print("AttributeError:", error)
""", run="fresh", caption="잘못된 예: self 없이 저장하면 객체에 남지 않아요")),
)

step2 = step("2단계. 입금 메서드로 상태 바꾸기", [r"self\.balance\s*\+=", r"self\.balance\s*=\s*self\.balance\s*\+"],
    reveal("think",
        text("deposit(5000) 다음 deposit(3000)을 부르면 잔액은 8000이 되어야 해요. 지금 잔액에 '더해야' 할까요, 새 값으로 '바꿔야' 할까요? 어느 객체의 잔액인지는 무엇으로 가리킬까요?")),
    reveal("concept",
        text("메서드 안에서 이 객체의 잔액은 self.balance예요. self.balance += amount 는 기존 잔액에 이번 금액을 더해 다시 저장해요. 반환값은 필요 없어요. 객체의 상태를 바꾸는 것 자체가 이 메서드의 일이에요.")),
    reveal("compare",
        code("UPDATE account SET balance = balance + 5000 WHERE owner = '민수';", language="sql")),
    reveal("code",
        code("""
    def deposit(self, amount):
        self.balance += amount
""", caption="deposit의 pass 자리")),
    reveal("predict",
        text("시작 잔액 0에서 5000, 3000을 차례로 입금하면 각 입금 뒤 잔액은 얼마일까요?")),
    reveal("result",
        code(CLASS_STEP2 + """
account = BankAccount('민수')
account.deposit(5000)
print(account.balance)
account.deposit(3000)
print(account.balance)
""", run="shared")),
    reveal("explain",
        text("호출할 때마다 같은 객체의 balance가 5000, 8000으로 쌓였어요. 객체는 메서드 호출 사이에도 상태를 기억해요."),
        code(CLASS_STEP2.replace("self.balance += amount  # 이 객체의 잔액에 더하기", "self.balance = amount   # 더하지 않고 덮어씀") + """
account = BankAccount('민수')
account.deposit(5000)
account.deposit(3000)
print(account.balance)
""", run="fresh", caption="잘못된 예: = 로 덮어쓰면 마지막 입금액만 남아요")),
)

step3 = step("3단계. 상태를 문장으로 돌려주기", [r"(?m)^\s+return\b"],
    reveal("think",
        text("맨 아래 print(account.show())가 '민수 잔액: 8000원'을 출력하려면 show는 문장을 출력해야 할까요, 돌려줘야 할까요? 문장에 필요한 두 값은 어디에 저장되어 있나요?")),
    reveal("concept",
        text("show는 self.owner와 self.balance를 읽어 f-string으로 문장을 만들고 return으로 돌려줘요. 1.4.2 함수 시범에서처럼, print만 하면 돌려주는 값이 None이라 None이 한 줄 더 찍혀요.")),
    reveal("compare",
        code("SELECT CONCAT(owner, ' 잔액: ', balance, '원') FROM account WHERE owner = '민수';", language="sql")),
    reveal("code",
        code("""
    def show(self):
        return f'{self.owner} 잔액: {self.balance}원'
""", caption="show의 pass 자리")),
    reveal("result",
        code(CLASS_DONE + """
account = BankAccount('민수')
account.deposit(5000)
account.deposit(3000)
print(account.show())
""", run="shared")),
    reveal("explain",
        text("예상 출력과 같아요. 세 메서드가 각각 '만들 때 기억하기 → 상태 바꾸기 → 상태 읽기'를 맡았어요."),
        code("""
class NoSelf:
    def show():            # self를 빠뜨림
        return '잔액'

try:
    NoSelf().show()
except TypeError as error:
    print("TypeError:", error)
""", run="fresh", caption="잘못된 예: 메서드 정의에 self를 빠뜨린 경우")),
)

step4 = step("4단계. 객체 두 개로 상태가 따로인지 확인하기", [],
    reveal("think",
        text("지은의 통장을 하나 더 만들어 1000원을 입금하면 민수의 잔액에도 영향이 있을까요? self 덕분에 무엇이 구분될까요?")),
    reveal("concept",
        text("같은 클래스로 만든 객체라도 속성은 객체마다 따로 저장돼요. 메서드는 하나지만, 부를 때마다 self가 그 객체를 가리켜서 그 객체의 속성만 바꿔요.")),
    reveal("result",
        code("""
minsu = BankAccount('민수')
jieun = BankAccount('지은')
minsu.deposit(5000)
jieun.deposit(1000)
minsu.deposit(3000)
print(minsu.show())
print(jieun.show())
print(vars(minsu), vars(jieun))
""", run="shared")),
    reveal("explain",
        text("민수는 8000원, 지은은 1000원이에요. 06의 상태표에서 호출마다 어느 객체의 잔액이 바뀌었는지 확인해 보세요.")),
)

implement = {"key": "implement", "blocks": [
    text("한 단계씩 열어 보세요. 단계 안의 힌트는 '다음 힌트' 버튼으로 하나씩 열려요."),
], "steps": [step1, step2, step3, step4]}

trace = {"key": "trace", "blocks": [
    table(["실행한 줄", "self가 가리키는 객체", "민수 balance", "지은 balance"], [
        ["minsu = BankAccount('민수')", "minsu (생성자)", "0", "-"],
        ["jieun = BankAccount('지은')", "jieun (생성자)", "0", "0"],
        ["minsu.deposit(5000)", "minsu", "0 → 5000", "0"],
        ["jieun.deposit(1000)", "jieun", "5000", "0 → 1000"],
        ["minsu.deposit(3000)", "minsu", "5000 → 8000", "1000"],
        ["minsu.show()", "minsu", "8000 (읽기만)", "1000"],
    ], caption="객체별 상태 변화 (4단계 코드 기준)"),
    text("메서드 안의 코드는 한 벌뿐이지만, 어느 객체로 불렀는지에 따라 self가 달라져서 바뀌는 값도 달라져요. SQL에서 같은 UPDATE 문이 WHERE 조건에 따라 다른 행을 바꾸는 것과 비슷해요."),
]}

final_code = code(CLASS_DONE + """
account = BankAccount('민수')
account.deposit(5000)
account.deposit(3000)
print(account.show())
""", run="fresh", caption="최종 제출용 (확인용 print는 모두 뺀 상태)")

verify = {"key": "verify", "blocks": [
    final_code,
    items(
        "None이 나오는가? show에 return이 없거나 print만 하고 있어요.",
        "잔액이 3000원인가? deposit에서 += 대신 = 를 썼어요.",
        "AttributeError: ... has no attribute 'balance' 가 나는가? __init__에서 self. 없이 저장했어요.",
        "TypeError: … takes 0 positional arguments but 1 was given 처럼 인수 개수가 맞지 않다는 오류가 나는가? 메서드 정의의 괄호에 self를 빠뜨렸어요.",
    ),
]}

basic_solution = code(CLASS_DONE + """
account = BankAccount('민수')
account.deposit(5000)
account.deposit(3000)
print(account.show())
""", run="fresh", caption="기본 코드")

default_solution = code("""
class BankAccount:
    def __init__(self, owner, balance=0):    # 시작 잔액을 받을 수도 있게
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount

    def show(self):
        return self.owner + ' 잔액: ' + str(self.balance) + '원'

account = BankAccount('민수')
account.deposit(5000)
account.deposit(3000)
print(account.show())
""", run="fresh", caption="다른 방법: 시작 잔액 기본값, + 로 문장 잇기")

solution = {"key": "solution", "title": "08. 전체 정답 코드 (직접 풀어 본 뒤 여세요)", "blocks": [
    basic_solution, default_solution,
    table(["", "기본 코드", "다른 방법"], [
        ["시작 잔액", "항상 0", "BankAccount('민수', 10000)처럼 정할 수 있음 (1.4.3 다른 문제의 Account와 같은 모양)"],
        ["문장 만들기", "f-string", "+ 로 잇기. 숫자는 str()로 바꿔야 함"],
        ["주의", "-", "str() 없이 이으면 TypeError"],
    ]),
]}

summary = {"key": "summary", "blocks": [
    table(["문법", "사용 목적", "기본 사용법", "돌려주는 값", "주의사항", "SQL에 빗대면"], [
        ["class", "설계도 정의", "class BankAccount:", "-", "이름은 대문자로 시작", "CREATE TABLE"],
        ["객체 생성", "실제 대상 만들기", "BankAccount('민수')", "객체", "이때 __init__ 실행", "INSERT 한 행"],
        ["__init__", "속성 시작값", "self.owner = owner", "없음", "self.를 붙여야 남음", "열의 DEFAULT"],
        ["메서드", "상태 바꾸기·읽기", "def deposit(self, amount):", "정하기 나름", "첫 매개변수는 self", "UPDATE / SELECT"],
        ["self", "그 객체 자신", "self.balance += amount", "-", "호출할 때는 넘기지 않음", "WHERE로 고른 그 행"],
        ["vars(객체)", "속성 확인", "print(vars(account))", "dict", "확인용", "SELECT *"],
    ]),
]}

practice = {"key": "practice", "blocks": [
    items(
        "account.deposit(5000)을 BankAccount.deposit(…) 모양으로 바꿔 쓸 수 있나요? 괄호에 무엇이 들어가나요?",
        "show 안에서 self.owner 대신 owner라고 쓰면 어떤 오류가 날까요? 왜 그럴까요?",
        "객체를 만들 때마다 balance가 0인 이유를 __init__으로 설명해 보세요.",
    ),
    table(["수준", "응용문제"], [
        ["기초", "withdraw(amount) 메서드를 추가해 잔액에서 빼 보세요. 8000원에서 2000원을 빼면 '민수 잔액: 6000원'."],
        ["중간", "잔액보다 큰 금액을 빼려 하면 빼지 않고 False를 돌려주게 해 보세요. (1.4.3의 '은행 계좌 클래스 완성하기' 문제)"],
        ["심화", "입금·출금 기록을 리스트 속성 history에 쌓고, show에서 거래 횟수도 함께 보여 주세요."],
    ]),
    code(CLASS_DONE.rstrip("\n") + """

    def withdraw(self, amount):
        self.balance -= amount

account = BankAccount('민수')
account.deposit(5000)
account.deposit(3000)
account.withdraw(2000)
print(account.show())
""", run="fresh", caption="기초 응용 확인용"),
]}


if __name__ == "__main__":
    build_and_save(
        PROBLEM_ID, ["classes"],
        [analysis, concepts, inspect, plan, implement, trace, verify, solution, summary, practice],
        must_match_expected=[final_code, basic_solution, default_solution],
        verified_with="Python 3.13 (사이트 실행기 Pyodide 0.29.3과 같은 버전)에서 실행해 확인했어요.",
    )
