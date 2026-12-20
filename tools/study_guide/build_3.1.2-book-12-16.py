"""NumPy 시범 문제 '학생 점수 배열 다루기'(3.1.2-book-12-16)의 단계 학습 도움을 만듭니다.

  python tools/study_guide/build_3.1.2-book-12-16.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blocks import build_and_save, code, items, note, reveal, step, table, text  # noqa: E402

PROBLEM_ID = "3.1.2-book-12-16"
DATA = [[88, 92, 75, 60], [95, 81, 67, 90], [72, 58, 99, 85]]
MAKE = """
scores = np.array([
    [88, 92, 75, 60],   # 1번 학생
    [95, 81, 67, 90],   # 2번 학생
    [72, 58, 99, 85],   # 3번 학생
])
"""

analysis = {"key": "analysis", "blocks": [
    text("시작 코드에는 import만 있어요. 배열을 직접 만들고 다섯 가지를 차례로 출력해요. 다섯 가지는 서로 독립적이라 하나씩 쓰고 실행하며 확인하기 좋아요."),
    table(["#", "출력할 것", "필요한 기능"], [
        ["1", "shape", "배열의 모양 (행 수, 열 수)"],
        ["2", "2번 학생 점수", "행 하나 꺼내기 (인덱싱)"],
        ["3", "세 번째 과목 점수", "모든 행에서 열 하나 꺼내기 (슬라이싱)"],
        ["4", "모든 점수 + 5", "반복문 없이 한 번에 계산 (브로드캐스팅)"],
        ["5", "1차원으로 편 배열", "모양 바꾸기 (flatten)"],
    ], caption="요구사항 정리"),
    text("'2번 학생', '세 번째 과목'은 사람이 세는 번호(1부터)예요. 배열의 위치 번호는 0부터라서 2번 학생은 1, 세 번째 과목은 2예요. 이 번호 바꾸기가 이 문제에서 가장 틀리기 쉬운 곳이에요."),
    code("""
shape: (3, 4)
2번 학생: [95 81 67 90]
세 번째 과목: [75 67 99]
5점씩 더한 점수:
[[ 93  97  80  65]
 [100  86  72  95]
 [ 77  63 104  90]]
1차원: [88 92 75 60 95 81 67 90 72 58 99 85]
""", language="text", caption="문제에서 요구한 최종 출력"),
]}

concepts = {"key": "concepts", "blocks": [
    table(["개념", "뜻", "예"], [
        ["ndarray", "같은 자료형 값이 격자로 놓인 배열", "np.array([[1, 2], [3, 4]])"],
        ["shape", "각 축(차원)의 길이를 담은 튜플", "(3, 4) = 3행 4열"],
        ["인덱스", "0부터 시작하는 위치 번호", "scores[1] = 두 번째 행"],
        ["슬라이스 :", "그 축의 전부(또는 범위)", "scores[:, 2] = 모든 행의 세 번째 열"],
        ["브로드캐스팅", "모양이 다른 값끼리 자동으로 늘려 계산", "scores + 5 = 모든 칸에 5"],
        ["axis", "계산할 방향. 0은 행 방향(세로), 1은 열 방향(가로)", "scores.mean(axis=1) = 학생별 평균"],
    ]),
    text("SQL 테이블은 열 이름과 조건으로 값을 고르지만, NumPy 배열은 이름 없이 위치 번호 [행, 열]로 골라요. 그래서 '몇 번째 행·열인지'를 정확히 세는 것이 중요해요. Python 리스트와 달리 + 5 같은 계산이 모든 칸에 한꺼번에 적용되는 것도 큰 차이예요."),
    code("""
import numpy as np

a = [1, 2, 3]
b = np.array([1, 2, 3])
print(b + 5)
try:
    print(a + 5)
except TypeError as error:
    print("리스트는:", error)
""", run="fresh", caption="리스트와 배열의 차이"),
]}

inspect = {"key": "inspect", "title": "03. 만든 배열의 구조 확인 (0단계)", "blocks": [
    text("이 문제는 데이터를 직접 만들어요. 만든 직후에 모양과 자료형부터 확인하면, 행과 열을 거꾸로 넣거나 숫자를 빠뜨린 실수를 바로 찾을 수 있어요."),
    code(MAKE + """
print(scores)
print(type(scores), scores.dtype)
print(scores.ndim, scores.shape, scores.size)
""", run="shared", caption="배열 만들고 확인 (이 배열을 다음 단계에서 계속 써요)"),
    text("2차원(ndim 2), 3행 4열(shape), 값 12개(size), 정수(int64) 배열이에요. 출력에서 바깥 대괄호 안에 행마다 대괄호가 하나씩 있는 모양이 2차원 배열이에요."),
]}

plan = {"key": "plan", "blocks": [
    items(
        "학생별 점수를 행으로 넣어 3행 4열 배열을 만들고 shape를 출력한다.",
        "2번 학생은 위치 1의 행을 꺼낸다.",
        "세 번째 과목은 모든 행(:)의 위치 2의 열을 꺼낸다.",
        "배열에 5를 더해 새 배열을 출력한다(원래 배열은 그대로).",
        "배열을 한 줄로 펴서 출력한다.",
        ordered=True,
    ),
]}

step1 = step("1단계. 2차원 배열 만들고 shape 출력하기", [r"np\.array\s*\(\s*\[\s*\["],
    reveal("think",
        text("학생 3명 × 과목 4개를 배열로 만들 때, 학생 한 명의 점수 네 개는 행이 되어야 할까요, 열이 되어야 할까요? shape는 어떤 값으로 나와야 할까요?")),
    reveal("concept",
        text("np.array에 '리스트의 리스트'를 넣으면 안쪽 리스트 하나가 한 행이 돼요. 학생마다 안쪽 리스트를 하나씩 만들면 3행 4열이에요. scores.shape는 (행 수, 열 수) 튜플을 돌려줘요. 괄호 없이 속성으로 읽어요(함수가 아님).")),
    reveal("code",
        code(MAKE + """
print("shape:", scores.shape)
""")),
    reveal("result",
        code('print("shape:", scores.shape)', run="shared")),
    reveal("explain",
        note("scores.shape() 처럼 괄호를 붙이면 TypeError: 'tuple' object is not callable 오류가 나요. shape는 값(속성)이라 괄호 없이 써요.", tone="warn"),
        code("""
try:
    scores.shape()
except TypeError as error:
    print("TypeError:", error)
""", run="isolated", caption="괄호를 붙인 경우")),
)

step2 = step("2단계. 2번 학생 점수 꺼내기 (행)", [r"scores\s*\[\s*1\s*\]"],
    reveal("think",
        text("'2번 학생'은 몇 번째 행이고, 위치 번호로는 몇일까요? 행 하나를 통째로 꺼낼 때 열 번호도 써야 할까요?")),
    reveal("concept",
        text("배열 이름 뒤 대괄호에 숫자 하나만 쓰면 그 위치의 행 전체를 꺼내요. 위치는 0부터이므로 2번 학생은 scores[1]이에요. 결과는 값 4개짜리 1차원 배열이에요.")),
    reveal("code",
        code('print("2번 학생:", scores[1])')),
    reveal("result",
        code("""
print("2번 학생:", scores[1])
print(scores[1].shape)
""", run="shared")),
    reveal("explain",
        text("[95 81 67 90]이 나왔고 모양은 (4,)예요. 2차원에서 행 하나를 꺼내면 1차원이 돼요."),
        code('print("scores[2] 는:", scores[2])', run="isolated", caption="잘못된 예: 사람이 세는 번호 2를 그대로 쓴 경우 (3번 학생이 나옴)")),
)

step3 = step("3단계. 세 번째 과목 점수 꺼내기 (열)", [r"\[\s*:\s*,\s*2\s*\]"],
    reveal("think",
        text("이번에는 학생 세 명 모두의, 같은 과목 하나예요. 행은 '전부', 열은 '세 번째 하나'예요. [행, 열] 모양으로 쓴다면 행 자리에는 무엇을 넣을까요?")),
    reveal("concept",
        text("scores[행, 열]처럼 쉼표로 두 축을 함께 지정해요. 콜론(:)만 쓰면 그 축의 전부라는 뜻이에요. 그래서 scores[:, 2]는 '모든 행의, 위치 2(세 번째) 열'이에요.")),
    reveal("code",
        code('print("세 번째 과목:", scores[:, 2])')),
    reveal("predict",
        text("1번 학생의 세 번째 점수는 75, 2번은 67, 3번은 99예요. 결과는 몇 개짜리 배열일까요?")),
    reveal("result",
        code("""
print("세 번째 과목:", scores[:, 2])
print(scores[0, 2], scores[1, 2], scores[2, 2])   # 한 칸씩 꺼내 비교
""", run="shared")),
    reveal("explain",
        text("세 칸을 하나씩 꺼낸 값과 같아요. 열을 꺼내도 결과는 세로가 아니라 가로로 찍힌 1차원 배열 [75 67 99]예요."),
        code('print("scores[2] 는:", scores[2])', run="isolated", caption="잘못된 예: 콜론 없이 2만 쓰면 열이 아니라 3번 학생 행이 나와요")),
)

step4 = step("4단계. 모든 점수에 5점 더하기 (브로드캐스팅)", [r"scores\s*\+\s*5\b"],
    reveal("think",
        text("12칸 모두에 5를 더하려면 반복문 두 개가 필요할 것 같지만, 문제는 반복문 없이 하라고 해요. 배열과 숫자 하나를 더하면 어떻게 될까요? 원래 scores도 바뀔까요?")),
    reveal("concept",
        text("배열 + 숫자는 숫자를 배열 모양으로 늘려서 모든 칸에 더해요(브로드캐스팅). 결과는 새 배열이고, scores는 그대로예요. 바꾸고 싶으면 scores = scores + 5 처럼 다시 담아야 해요. 이 문제는 원래 점수를 바꾸라고 하지 않았어요.")),
    reveal("code",
        code("""
print("5점씩 더한 점수:")
print(scores + 5)
""")),
    reveal("result",
        code("""
print("5점씩 더한 점수:")
print(scores + 5)
print(scores[0])     # 원래 배열은 그대로인지 확인
""", run="shared")),
    reveal("explain",
        text("모든 칸이 5씩 커졌고 원래 scores의 첫 행은 88로 시작해 그대로예요. 출력에서 숫자 앞 공백은 NumPy가 자리를 맞춰 보여 주는 것이라 그대로 두면 돼요(104 때문에 세 자리로 맞춰짐)."),
        text("모양이 맞으면 배열끼리도 계산돼요. 예를 들어 과목별 가산점 [1, 2, 3, 4]를 더하면 행마다 같은 가산점이 더해져요."),
        code("print(scores + np.array([1, 2, 3, 4]))", run="isolated", caption="응용: (3, 4) + (4,) 브로드캐스팅")),
)

step5 = step("5단계. 1차원으로 펴기", [r"flatten\s*\(", r"ravel\s*\(", r"reshape\s*\(\s*-1", r"reshape\s*\(\s*12"],
    reveal("think",
        text("3행 4열을 한 줄로 펴면 값의 순서는 어떻게 될까요? 1번 학생 점수가 먼저 다 나올까요, 과목별로 섞일까요?")),
    reveal("concept",
        text("scores.flatten()은 행을 차례로 이어 붙인 1차원 배열을 돌려줘요. 1번 학생 4개, 2번 학생 4개, 3번 학생 4개 순서예요. scores.reshape(-1)도 같은 결과예요(-1은 '알아서 맞춰라'). 둘 다 원래 scores의 모양은 바꾸지 않아요.")),
    reveal("code",
        code('print("1차원:", scores.flatten())')),
    reveal("result",
        code("""
print("1차원:", scores.flatten())
print(scores.flatten().shape, scores.shape)
print(scores.reshape(-1))
""", run="shared")),
    reveal("explain",
        text("값 12개가 행 순서대로 이어졌고 모양이 (12,)가 됐어요. 원래 scores는 여전히 (3, 4)예요. 반대로 1차원 12개를 reshape(3, 4)로 다시 표로 만들 수도 있어요(3.1.1의 '월별 판매량을 분기별 표로' 문제)."),
    ),
)

implement = {"key": "implement", "blocks": [
    text("한 단계씩 열어 보세요. 단계 안의 힌트는 '다음 힌트' 버튼으로 하나씩 열려요."),
], "steps": [step1, step2, step3, step4, step5]}

matrix_rows = [[f"행 {r} ({r + 1}번 학생)"] + [str(v) for v in row] for r, row in enumerate(DATA)]
trace = {"key": "trace", "blocks": [
    table(["scores", "열 0 (과목1)", "열 1 (과목2)", "열 2 (과목3)", "열 3 (과목4)"], matrix_rows,
          caption="배열을 행렬로 그린 모습 (위치 번호는 0부터)"),
    table(["코드", "고르는 칸", "결과 shape"], [
        ["scores", "전체", "(3, 4)"],
        ["scores[1]", "행 1 전체", "(4,)"],
        ["scores[:, 2]", "모든 행의 열 2", "(3,)"],
        ["scores[1, 2]", "행 1, 열 2 한 칸 (67)", "() 값 하나"],
        ["scores + 5", "전체, 칸마다 +5", "(3, 4)"],
        ["scores.flatten()", "전체를 한 줄로", "(12,)"],
    ], caption="코드별로 고르는 칸과 결과 모양"),
    text("axis는 '이 방향을 따라 모아서 줄인다'는 뜻이에요. axis=0은 세로로 모아 과목별 값이, axis=1은 가로로 모아 학생별 값이 나와요."),
    code("""
print("과목별 평균 (axis=0):", scores.mean(axis=0))
print("학생별 평균 (axis=1):", scores.mean(axis=1))
print(scores.mean(axis=0).shape, scores.mean(axis=1).shape)
""", run="shared", caption="axis 방향 비교"),
]}

final_code = code("""
import numpy as np

scores = np.array([
    [88, 92, 75, 60],
    [95, 81, 67, 90],
    [72, 58, 99, 85],
])

print("shape:", scores.shape)
print("2번 학생:", scores[1])
print("세 번째 과목:", scores[:, 2])
print("5점씩 더한 점수:")
print(scores + 5)
print("1차원:", scores.flatten())
""", run="fresh", caption="최종 제출용")

verify = {"key": "verify", "blocks": [
    final_code,
    items(
        "shape가 (4, 3)인가? 학생과 과목을 거꾸로 넣었어요.",
        "2번 학생에 [72 58 99 85]가 나오는가? 위치 번호 2를 썼어요(0부터 세면 1).",
        "세 번째 과목에 학생 한 명의 점수 4개가 나오는가? [:, 2]의 콜론과 쉼표를 확인해요.",
        "5점을 더한 배열이 리스트처럼 쉼표로 찍히는가? np.array가 아니라 리스트를 쓰고 있어요.",
    ),
]}

reshape_solution = code("""
import numpy as np

scores = np.array([88, 92, 75, 60, 95, 81, 67, 90, 72, 58, 99, 85]).reshape(3, 4)

print("shape:", scores.shape)
print("2번 학생:", scores[1])
print("세 번째 과목:", scores[:, 2])
print("5점씩 더한 점수:")
print(scores + 5)
print("1차원:", scores.ravel())
""", run="fresh", caption="다른 방법: 1차원으로 만든 뒤 reshape, 펴기는 ravel")

solution = {"key": "solution", "title": "08. 전체 정답 코드 (직접 풀어 본 뒤 여세요)", "blocks": [
    final_code, reshape_solution,
    table(["", "행마다 리스트로 만들기", "reshape로 만들기"], [
        ["장점", "학생별 행이 눈에 보여 실수가 적어요", "데이터가 한 줄로 주어질 때 편해요"],
        ["주의", "행마다 값 개수가 같아야 해요", "값 개수가 행 × 열과 같아야 해요(12 = 3 × 4)"],
        ["펴기", "flatten(): 항상 새 배열", "ravel(): 가능하면 원래 데이터를 그대로 보여 줌(바꾸면 원본도 바뀔 수 있음)"],
    ]),
]}

summary = {"key": "summary", "blocks": [
    table(["문법", "사용 목적", "기본 사용법", "돌려주는 값", "주의사항"], [
        ["np.array", "배열 만들기", "np.array([[…], […]])", "ndarray", "행마다 길이가 같아야 함"],
        ["shape", "모양 확인", "scores.shape", "튜플 (3, 4)", "괄호 없이 속성"],
        ["[i]", "행 하나", "scores[1]", "1차원 배열", "0부터 셈"],
        ["[:, j]", "열 하나", "scores[:, 2]", "1차원 배열", "콜론은 '전부'"],
        ["[i, j]", "한 칸", "scores[1, 2]", "값 하나", "-"],
        ["배열 + 숫자", "모든 칸 계산", "scores + 5", "새 배열", "원본은 그대로"],
        ["flatten / reshape", "모양 바꾸기", "scores.flatten(), reshape(3, 4)", "새 배열", "값 개수가 맞아야 함"],
        ["axis", "계산 방향", "scores.mean(axis=1)", "배열", "0은 세로(과목별), 1은 가로(학생별)"],
    ]),
]}

practice = {"key": "practice", "blocks": [
    items(
        "scores[1, :]와 scores[1]은 같은 결과일까요? 직접 실행해 확인해 보세요.",
        "3번 학생의 마지막 두 과목만 꺼내려면 어떻게 쓸까요? (힌트: 2, 2:)",
        "scores.mean(axis=0)의 결과 개수가 4인 이유를 shape로 설명해 보세요.",
    ),
    table(["수준", "응용문제"], [
        ["기초", "학생별 총점(axis=1의 sum)을 출력해 보세요."],
        ["중간", "90점 이상인 칸만 True인 배열을 만들고, 그런 점수가 몇 개인지 세어 보세요."],
        ["심화", "과목별 최고점을 받은 학생 번호(1부터)를 출력해 보세요. (힌트: argmax와 axis)"],
    ]),
    code("""
print(scores.sum(axis=1))
print(scores >= 90)
print((scores >= 90).sum())
""", run="shared", caption="기초·중간 응용 확인용"),
]}


if __name__ == "__main__":
    build_and_save(
        PROBLEM_ID, ["numpy"],
        [analysis, concepts, inspect, plan, implement, trace, verify, solution, summary, practice],
        must_match_expected=[final_code, reshape_solution],
    )
