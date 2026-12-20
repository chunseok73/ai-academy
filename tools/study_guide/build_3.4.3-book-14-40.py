"""시범 문제 '정리한 뒤 운동 시간별로 요약하기'(3.4.3-book-14-40)의 단계 학습 도움을 만듭니다.

코드 블록의 실행 결과는 손으로 쓰지 않고 이 스크립트가 직접 실행해 채웁니다.
사이트 실행기와 같은 환경(Python 3.13, pandas 2.3.3, numpy 2.2.5)에서 실행하세요.

  python tools/study_guide/build_3.4.3-book-14-40.py
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from runner import load_problem, run_guide  # noqa: E402
from review.study_guide import check_guide, guide_path  # noqa: E402

PROBLEM_ID = "3.4.3-book-14-40"


def text(value):
    return {"type": "text", "text": value}


def note(value, tone="tip"):
    return {"type": "note", "tone": tone, "text": value}


def items(*values, ordered=False):
    block = {"type": "list", "items": list(values)}
    if ordered:
        block["ordered"] = True
    return block


def code(source, language="python", run=None, caption=None):
    block = {"type": "code", "language": language, "code": source.strip("\n")}
    if run:
        block["run"] = run
        block["output"] = ""
    if caption:
        block["caption"] = caption
    return block


def table(headers, rows, caption=None):
    block = {"type": "table", "headers": headers, "rows": rows}
    if caption:
        block["caption"] = caption
    return block


def reveal(kind, *blocks, label=None):
    item = {"kind": kind, "blocks": list(blocks)}
    if label:
        item["label"] = label
    return item


def step(title, signals, *reveals):
    return {"title": title, "signals": signals, "reveals": list(reveals)}


# ---------------------------------------------------------------------------
analysis = {"key": "analysis", "blocks": [
    text("이 문제는 '정리'와 '요약' 두 덩어리예요. 정리 네 가지를 먼저 끝내고, 정리된 표로 요약 세 가지를 출력해요."),
    table(
        ["#", "해야 할 일", "SQL로 생각하면"],
        [
            ["1", "완전히 같은 행은 하나만 남기기", "SELECT DISTINCT *"],
            ["2", "Date가 빈 행 지우기", "DELETE … WHERE Date IS NULL"],
            ["3", "Duration이 120을 넘으면 120으로 바꾸기", "UPDATE … SET Duration = 120 WHERE Duration > 120"],
            ["4", "Calories 빈 값을 평균으로 채우기", "UPDATE … SET Calories = 평균 WHERE Calories IS NULL"],
            ["5", "정리 뒤 행 수 출력", "SELECT COUNT(*)"],
            ["6", "Duration별 Calories 평균(소수 첫째 자리)", "SELECT Duration, ROUND(AVG(Calories), 1) … GROUP BY Duration"],
            ["7", "Duration과 Calories의 상관계수(소수 둘째 자리)", "PostgreSQL·Oracle의 CORR(). MariaDB에는 없음"],
        ],
        caption="문제를 작은 작업 7개로 나눈 표",
    ),
    text("작업 사이의 선후 관계가 중요해요. 4번의 평균은 1~3번을 끝낸 표로 계산해야 예상 출력과 같아져요. 지우기 전의 행이 평균에 섞이면 값이 달라지기 때문이에요. 5~7번은 정리가 모두 끝난 뒤에 해요."),
    text("최종 출력은 아래 모양과 글자 하나까지 같아야 해요. 'Name: Calories, dtype: float64' 줄은 pandas가 결과(Series)를 출력할 때 스스로 붙이는 줄이에요."),
    code("""
정리 뒤 행 수: 6
Duration별 Calories 평균
Duration
45     346.1
60     379.6
120    282.4
Name: Calories, dtype: float64
Duration-Calories 상관계수: -0.34
""", language="text", caption="문제에서 요구한 최종 출력"),
]}

concepts = {"key": "concepts", "blocks": [
    table(
        ["Pandas", "SQL에서 익숙한 것", "핵심"],
        [
            ["DataFrame (df)", "테이블", "행과 열로 된 표. 이 문제의 df가 운동 기록 테이블이에요."],
            ["Series", "열 하나(또는 결과 한 줄짜리 목록)", "df[\"Calories\"]처럼 열 하나를 꺼내면 Series가 돼요."],
            ["index", "행 번호(ROWID 비슷한 것)", "왼쪽의 0, 1, 2… 행을 지워도 번호가 당겨지지 않아요."],
            ["NaN, None", "NULL", "빈 값. ==로 비교하지 않고 isna()로 확인해요."],
            ["True/False Series", "WHERE 조건식", "df[조건]처럼 표 뒤 대괄호에 넣으면 True인 행만 남아요."],
        ],
        caption="이 문제에 필요한 개념과 SQL 대응",
    ),
    text("SQL과 가장 다른 점은 '결과를 다시 담는다'는 습관이에요. df.drop_duplicates()나 df.dropna()는 SELECT처럼 새 표를 돌려줄 뿐 df를 바꾸지 않아요. 그래서 df = df.drop_duplicates()처럼 결과를 다시 df에 담아야 정리가 이어져요."),
    text("반대로 df.loc[행 조건, \"열\"] = 값 과 df[\"열\"] = 값 은 UPDATE처럼 df 자체를 바꿔요. 이 문제에서는 두 방식이 모두 쓰여요."),
    text("조건으로 행을 고르는 방법은 작은 예로 먼저 확인해 보세요. 조건식만 실행하면 행마다 True/False가 나오고, 그 결과를 대괄호에 넣으면 True인 행만 남아요."),
    code("""
import pandas as pd

t = pd.DataFrame({"a": [1, 5, 3]})
mask = t["a"] > 2      # WHERE a > 2 의 조건 부분
print(mask)
print(t[mask])         # 조건이 True인 행만
""", run="fresh", caption="불리언 조건(마스크)으로 행 고르기"),
    note("선수 학습: 3.2.1 Series·DataFrame·행 선택, 3.2.3 결측치·중복·형식 정리, 3.2.4 상관관계. 개념이 낯설면 그 단원의 개념 카드를 먼저 보세요."),
]}

inspect = {"key": "inspect", "title": "03. 원본 데이터 및 현재 상태 확인 (0단계)", "blocks": [
    text("SQL을 쓸 때 SELECT * 부터 해 보는 것처럼, 코드를 쓰기 전에 표를 먼저 봐요. 시작 코드는 그대로 두고 그 아래에 한 줄씩 넣어 실행해 보세요."),
    code("SELECT * FROM workout;", language="sql", caption="SQL이라면"),
    code("print(df)", run="shared", caption="Python: 표 전체 보기"),
    code("""
print(df.shape)     # (행 수, 열 수)
print(df.columns)   # 열 이름 목록
""", run="shared", caption="크기와 열 이름 확인"),
    code("df.info()", run="shared", caption="열마다 빈 값 수와 자료형 확인"),
    text("df.info()에서 Non-Null Count가 8이 아닌 열이 빈 값이 있는 열이에요. Date와 Calories가 7이니 각각 1개씩 비어 있어요. Dtype의 object는 문자열, int64는 정수, float64는 소수예요."),
    note("df.info()는 스스로 화면에 출력하고 아무 값도 돌려주지 않아요(None). 그래서 print(df.info())라고 쓰면 표 정보 아래에 None이 한 줄 더 찍혀요. info()는 print 없이 씁니다.", tone="warn"),
    code("print(df.isna().sum())", run="shared", caption="열마다 빈 값 개수 (SQL의 COUNT(*) - COUNT(열)과 같은 값)"),
    table(
        ["발견한 문제", "어디에서", "처리할 단계"],
        [
            ["완전히 같은 행", "2번 행과 3번 행", "1단계"],
            ["Date가 비어 있음 (None)", "5번 행", "2단계"],
            ["Duration 450분 (다른 기록보다 지나치게 김)", "4번 행", "3단계"],
            ["Calories가 비어 있음 (NaN)", "6번 행", "4단계"],
        ],
        caption="print(df) 결과를 보고 찾은 문제",
    ),
]}

plan = {"key": "plan", "blocks": [
    text("코드를 쓰기 전에 한글로 순서를 정해 보세요. 각 줄이 아래 05의 한 단계가 돼요."),
    items(
        "같은 행이 어떤 것인지 먼저 보고, 하나만 남긴다.",
        "Date가 빈 행을 먼저 보고, 그 행만 지운다.",
        "Duration이 120을 넘는 행을 먼저 보고, 그 칸만 120으로 바꾼다.",
        "1~3을 끝낸 표에서 Calories 평균을 구하고, 빈 칸을 그 평균으로 채운다.",
        "남은 행 수를 센다.",
        "Duration이 같은 행끼리 묶어 Calories 평균을 내고 소수 첫째 자리로 반올림한다.",
        "Duration과 Calories의 상관계수를 구해 소수 둘째 자리로 반올림하고, 450분을 바꾸기 전과 비교해 본다.",
        "확인용 print는 지우거나 주석 처리하고, 문제의 출력 형식대로만 출력한다.",
        ordered=True,
    ),
    note("한 단계를 쓸 때마다 실행해서 표가 기대한 대로 바뀌었는지 보고 다음 단계로 넘어가세요. SQL에서 조건을 하나씩 더해 가며 결과를 보는 것과 같은 방식이에요."),
]}

# ---- 05 단계별 직접 구현 -------------------------------------------------------
step1 = step("1단계. 중복 데이터 확인 및 제거", [r"drop_duplicates\s*\("],
    reveal("think",
        text("완전히 같은 행이 있는지 어떻게 확인할까요? SQL에서 DELETE 전에 SELECT로 대상을 먼저 보듯이, 지우기 전에 무엇을 먼저 출력해 보면 좋을까요?")),
    reveal("concept",
        text("df.duplicated()는 행마다 '앞에 똑같은 행이 이미 있었는가'를 True/False로 돌려줘요(Series). 모든 열의 값이 같아야 같은 행으로 봐요."),
        text("keep 매개변수는 어느 쪽을 중복으로 표시할지 정해요. 기본값 keep=\"first\"는 처음 나온 행은 False, 두 번째부터 True예요. keep=False는 겹치는 행을 모두 True로 표시해서, 어떤 행들이 서로 같은지 한눈에 볼 때 써요."),
        text("df.drop_duplicates()는 중복(True)인 행을 뺀 새 표를 돌려줘요. df 자체는 바뀌지 않으니 df = df.drop_duplicates()로 다시 담아요.")),
    reveal("compare",
        code("""
-- 같은 행이 있는지 확인
SELECT Duration, Date, Pulse, Maxpulse, Calories, COUNT(*)
FROM workout
GROUP BY Duration, Date, Pulse, Maxpulse, Calories
HAVING COUNT(*) > 1;

-- 같은 행을 하나만 남긴 결과
SELECT DISTINCT * FROM workout;
""", language="sql")),
    reveal("syntax",
        table(["문법", "매개변수", "돌려주는 값"], [
            ["df.duplicated(keep=\"first\")", "keep: \"first\", \"last\", False", "행마다 True/False인 Series"],
            ["df[df.duplicated(keep=False)]", "대괄호 안에 True/False Series", "True인 행만 남긴 DataFrame"],
            ["df.drop_duplicates()", "subset=[열 이름] 으로 일부 열만 기준 가능", "중복을 뺀 새 DataFrame"],
        ])),
    reveal("code",
        code("""
print(df[df.duplicated(keep=False)])   # 지울 대상 먼저 보기
df = df.drop_duplicates()              # 하나만 남기고 다시 담기
print(df)
print(len(df))
""")),
    reveal("predict",
        text("원본은 8행이고 2번 행과 3번 행이 같아요. 지운 뒤 몇 행이 남고, 어느 번호의 행이 사라질까요?")),
    reveal("result",
        code("print(df[df.duplicated(keep=False)])", run="shared", caption="지울 대상"),
        code("""
df = df.drop_duplicates()
print(df)
print(len(df))
""", run="shared", caption="지운 뒤")),
    reveal("explain",
        text("8행이 7행이 되었고, 두 번째로 나온 3번 행이 빠졌어요. 왼쪽 번호가 0, 1, 2, 4…로 3을 건너뛰는 것은 index가 원래 번호를 그대로 갖고 있기 때문이에요. 틀린 것이 아니에요."),
        note("df.drop_duplicates()만 쓰고 df =를 빼면 실행은 되지만 df는 그대로 8행이에요. 다음 단계에서 행 수가 이상하면 이 부분부터 확인하세요.", tone="warn")),
)

step2 = step("2단계. Date 결측값 제거", [r"dropna\s*\([^)]*Date", r"\[\s*[\"']Date[\"']\s*\]\s*\.\s*(notna|notnull)\s*\("],
    reveal("think",
        text("빈 값은 Date에도 Calories에도 하나씩 있어요. 이번에 지울 것은 Date가 빈 행뿐이에요. Calories가 빈 행까지 지워지지 않게 하려면 무엇을 알려 줘야 할까요?")),
    reveal("concept",
        text("df[\"Date\"].isna()는 Date 열이 비어 있는 행만 True인 Series를 돌려줘요. SQL에서 = NULL이 아니라 IS NULL을 쓰는 것처럼, pandas에서도 == None 대신 isna()를 써요."),
        text("df.dropna()는 빈 값이 있는 행을 뺀 새 표를 돌려줘요. 아무 매개변수 없이 쓰면 어느 열이든 하나라도 비어 있으면 그 행을 지워요. subset=[\"Date\"]를 주면 Date 열만 보고 판단해요. subset에는 열 이름 목록(리스트)을 넣어요.")),
    reveal("compare",
        code("""
SELECT * FROM workout WHERE Date IS NULL;   -- 대상 확인
DELETE FROM workout WHERE Date IS NULL;     -- 지우기
""", language="sql")),
    reveal("syntax",
        table(["문법", "뜻", "돌려주는 값"], [
            ["df[\"Date\"].isna()", "Date가 비어 있는가", "True/False Series"],
            ["df.dropna()", "어느 열이든 비면 행 삭제", "새 DataFrame"],
            ["df.dropna(subset=[\"Date\"])", "Date가 비었을 때만 행 삭제", "새 DataFrame"],
        ])),
    reveal("code",
        code("""
print(df[df["Date"].isna()])        # 지울 대상 먼저 보기
df = df.dropna(subset=["Date"])     # Date가 빈 행만 지우고 다시 담기
print(df)
print(len(df))
""")),
    reveal("predict",
        text("지금 7행이에요. 5번 행만 빠지면 몇 행이 되고, Calories가 빈 6번 행은 어떻게 되어야 할까요?")),
    reveal("result",
        code("print(df[df[\"Date\"].isna()])", run="shared", caption="지울 대상"),
        code("""
df = df.dropna(subset=["Date"])
print(df)
print(len(df))
""", run="shared", caption="지운 뒤")),
    reveal("explain",
        text("5번 행만 빠져 6행이 되었고, Calories가 빈 6번 행은 남아 있어요. 이 빈 값은 4단계에서 평균으로 채울 거예요."),
        text("subset 없이 dropna()를 쓰면 어떻게 되는지 같은 표로 확인해 보세요. 6번 행까지 지워져 5행이 돼요. 그러면 4단계에서 채울 빈 값이 사라지고 행 수가 예상(6)과 달라져요."),
        code("print(df.dropna())", run="isolated", caption="잘못된 예: subset 없이 쓰면 Calories가 빈 행도 지워져요")),
)

step3 = step("3단계. 조건에 따른 데이터 변경", [
        r"loc\s*\[[^\]]*Duration[^\]]*\]\s*=\s*120",
        r"clip\s*\(",
        r"[\"']Duration[\"']\s*\]\s*=.*(where|mask)\s*\(",
    ],
    reveal("think",
        text("SQL이라면 UPDATE workout SET Duration = 120 WHERE Duration > 120 한 줄이에요. Python에서도 '어느 행', '어느 열', '무슨 값' 세 가지를 정해야 해요. 바꾸기 전에 대상 행을 먼저 볼 수 있을까요?")),
    reveal("concept",
        text("df.loc[행 조건, 열 이름]은 표에서 칸을 고르는 문법이에요. 쉼표 앞은 행(여기서는 True/False 조건), 쉼표 뒤는 열 이름이에요. 이렇게 고른 칸에 = 값을 대입하면 그 칸만 바뀌고, df 자체가 바뀌어요(UPDATE와 같아요)."),
        text("구조로 보면 df.loc[행 조건, 컬럼명] = 변경할 값 이에요. 행 조건 자리에 condition = df[\"Duration\"] > 120 처럼 미리 만든 조건을 넣으면 읽기 쉬워요.")),
    reveal("compare",
        code("""
SELECT * FROM workout WHERE Duration > 120;          -- 대상 확인
UPDATE workout SET Duration = 120 WHERE Duration > 120;
""", language="sql"),
        table(["SQL", "Python"], [
            ["WHERE Duration > 120", "condition = df[\"Duration\"] > 120"],
            ["SET Duration", "열 자리에 \"Duration\""],
            ["= 120", "= 120"],
        ])),
    reveal("syntax",
        table(["문법", "뜻"], [
            ["df[\"Duration\"] > 120", "행마다 True/False (WHERE 조건)"],
            ["df.loc[condition]", "조건이 True인 행 전체 보기"],
            ["df.loc[condition, \"Duration\"]", "그 행들의 Duration 칸만"],
            ["df.loc[condition, \"Duration\"] = 120", "그 칸들을 120으로 바꾸기"],
        ])),
    reveal("code",
        code("""
condition = df["Duration"] > 120
print(df.loc[condition])                 # 바꿀 대상 먼저 보기
df.loc[condition, "Duration"] = 120      # 그 칸만 120으로
print(df)
""")),
    reveal("result",
        code("""
condition = df["Duration"] > 120
print(condition)
""", run="shared", caption="조건만 실행해 보기: 4번 행만 True"),
        code("print(df.loc[condition])", run="shared", caption="바꿀 대상"),
        code("""
df.loc[condition, "Duration"] = 120
print(df)
""", run="shared", caption="바꾼 뒤")),
    reveal("explain",
        text("4번 행의 Duration만 450에서 120으로 바뀌었고 다른 칸은 그대로예요. 이 대입은 새 표를 돌려주지 않고 df를 직접 바꾸므로 df =를 앞에 붙이지 않아요."),
        note("df[condition][\"Duration\"] = 120 처럼 대괄호를 두 번 이어 쓰면 잠깐 만든 사본만 바뀌고 df는 그대로예요. pandas가 SettingWithCopyWarning 경고를 보여 주기도 해요. 고르기와 바꾸기는 loc[행, 열] 한 번으로 하세요.", tone="warn"),
        text("같은 일을 df[\"Duration\"] = df[\"Duration\"].clip(upper=120) 으로도 할 수 있어요. clip은 값의 위쪽(또는 아래쪽) 한계를 정하는 함수예요. 08의 간결한 코드에서 써요.")),
)

step4 = step("4단계. 평균 계산 및 결측값 채우기", [r"fillna\s*\("],
    reveal("think",
        text("빈 Calories를 무엇으로 채울지는 문제에 나와 있어요(평균). 그렇다면 평균은 어느 시점의 표로 계산해야 할까요? 그리고 빈 칸(NaN)은 평균 계산에 들어갈까요?")),
    reveal("concept",
        text("df[\"Calories\"].mean()은 Calories 열의 평균을 소수(float) 하나로 돌려줘요. SQL의 AVG가 NULL을 빼고 계산하듯 mean()도 NaN을 빼고 계산해요."),
        text("시리즈.fillna(값)은 빈 칸을 그 값으로 채운 새 Series를 돌려줘요. 원래 열은 그대로이므로 df[\"Calories\"] = df[\"Calories\"].fillna(평균)처럼 열에 다시 넣어요.")),
    reveal("compare",
        code("""
SELECT AVG(Calories) FROM workout;                  -- NULL은 빼고 평균

SELECT Duration, COALESCE(Calories, (SELECT AVG(Calories) FROM workout)) AS Calories
FROM workout;                                       -- 조회할 때 채우기
""", language="sql"),
        text("UPDATE로 채운다면 MariaDB·MySQL은 같은 테이블을 UPDATE하면서 서브쿼리로 읽는 것을 막아서, 평균을 변수에 먼저 담는 방식을 써요. 테이블을 바꾸는 쪽은 Python의 df[\"Calories\"] = … 와 같은 동작이에요.")),
    reveal("syntax",
        table(["문법", "돌려주는 값", "주의"], [
            ["df[\"Calories\"].mean()", "소수 하나 (float)", "NaN은 빼고 계산"],
            ["df[\"Calories\"].fillna(값)", "빈 칸을 채운 새 Series", "다시 열에 담아야 반영"],
            ["df[\"Calories\"] = …", "없음 (df의 열을 바꿈)", "UPDATE와 같은 동작"],
        ])),
    reveal("code",
        code("""
avg = df["Calories"].mean()
print(avg)
print(df[df["Calories"].isna()])                 # 채울 대상 먼저 보기
df["Calories"] = df["Calories"].fillna(avg)      # 채우고 열에 다시 담기
print(df)
""")),
    reveal("predict",
        text("지금 Calories 값은 409.1, 479.0, 340.0, 282.4, (빈 칸), 250.7이에요. 빈 칸을 뺀 5개의 평균을 손으로 계산해 보세요. 1761.2 ÷ 5 는 얼마일까요?")),
    reveal("result",
        code("""
avg = df["Calories"].mean()
print(avg)
print(df[df["Calories"].isna()])
""", run="shared", caption="평균과 채울 대상"),
        code("""
df["Calories"] = df["Calories"].fillna(avg)
print(df)
""", run="shared", caption="채운 뒤")),
    reveal("explain",
        text("평균은 352.24이고 6번 행의 빈 칸이 352.24로 채워졌어요. 다른 값이 409.10처럼 보이는 것은 pandas가 한 열의 소수 자리를 맞춰 보여 주기 때문이고, 값이 바뀐 것은 아니에요."),
        text("순서가 왜 중요한지 확인해 보세요. 2단계(Date가 빈 행 지우기) 전에 평균을 내면 지워질 행의 300.0이 섞여 평균이 달라지고, 결국 그룹 평균과 상관계수까지 예상 출력과 달라져요."),
        code("""
early = df.drop_duplicates()        # 시작 코드의 원본에서 중복만 지운 상태
print(early["Calories"].mean())     # Date가 빈 행이 아직 섞여 있음
""", run="starter", caption="비교: 너무 일찍 평균을 낸 경우"),
        note("df[\"Calories\"].fillna(avg, inplace=True)는 pandas 버전에 따라 df에 반영되지 않고 경고만 날 수 있어요. 결과를 열에 다시 담는 방식이 가장 확실해요.", tone="warn")),
)

step5 = step("5단계. 행 수 확인", [r"len\s*\(\s*df\s*\)", r"df\s*\.\s*shape\s*\[\s*0\s*\]", r"정리 뒤 행 수"],
    reveal("think",
        text("정리가 끝난 표의 행 수는 SQL이라면 SELECT COUNT(*)예요. Python에서 표의 행 수를 알려 주는 방법은 0단계에서 이미 한 번 썼어요. 무엇이었을까요?")),
    reveal("concept",
        text("len(df)는 표의 행 수를 정수로 돌려줘요. df.shape는 (행 수, 열 수) 튜플이라 df.shape[0]도 행 수예요. df.count()는 열마다 빈 값이 아닌 개수를 세는 것이라 SQL의 COUNT(열)에 가까워요."),
        text("print(\"글자:\", 값)처럼 쉼표로 이어 쓰면 사이에 공백 한 칸이 들어가요. 예상 출력의 '정리 뒤 행 수: 6' 모양이 이렇게 만들어져요.")),
    reveal("compare",
        code("SELECT COUNT(*) AS 정리_뒤_행_수 FROM workout;", language="sql")),
    reveal("code",
        code("print(\"정리 뒤 행 수:\", len(df))")),
    reveal("result",
        code("print(\"정리 뒤 행 수:\", len(df))", run="shared"),
        code("print(df.shape)\nprint(df.count())", run="shared", caption="비교: shape와 count()")),
    reveal("explain",
        text("8행에서 중복 1행, Date가 빈 1행이 빠져 6행이에요. 3·4단계는 값을 바꿨을 뿐 행을 지우지 않았어요. 지금은 빈 칸을 모두 채웠으므로 count()도 열마다 6이에요.")),
)

step6 = step("6단계. 그룹별 집계", [r"groupby\s*\("],
    reveal("think",
        text("SQL이라면 SELECT Duration, ROUND(AVG(Calories), 1) FROM workout GROUP BY Duration 이에요. 이것을 '묶기 → 열 고르기 → 평균 → 반올림' 네 동작으로 나눠 보면, 각 동작은 무엇을 돌려줄까요?")),
    reveal("concept",
        text("df.groupby(\"Duration\")은 Duration 값이 같은 행끼리 묶어 둔 'GroupBy 객체'를 돌려줘요. 아직 계산은 하지 않은 상태라 그대로 출력하면 표가 아니라 객체 이름만 나와요."),
        text("묶음에서 [\"Calories\"]로 계산할 열을 고르면 'SeriesGroupBy'가 되고, 여기에 .mean()을 부르면 묶음마다 평균을 낸 Series가 돌아와요. 이 Series의 index가 Duration 값이에요. 마지막으로 Series의 .round(1)이 소수 첫째 자리까지 반올림한 새 Series를 돌려줘요."),
        text("groupby는 기본으로 묶는 값(45, 60, 120)을 작은 것부터 정렬해서 보여 줘요. ORDER BY Duration을 따로 쓴 것과 같은 모양이에요.")),
    reveal("compare",
        code("""
SELECT Duration, ROUND(AVG(Calories), 1) AS Calories
FROM workout
GROUP BY Duration
ORDER BY Duration;
""", language="sql")),
    reveal("syntax",
        table(["단계", "코드", "만들어지는 것"], [
            ["1. 묶기", "group = df.groupby(\"Duration\")", "DataFrameGroupBy (계산 전)"],
            ["2. 열 고르기", "calories = group[\"Calories\"]", "SeriesGroupBy (계산 전)"],
            ["3. 평균", "result = calories.mean()", "Series (index = Duration)"],
            ["4. 반올림", "result = result.round(1)", "Series"],
        ])),
    reveal("code",
        code("""
group = df.groupby("Duration")     # 1. 그룹 만들기
calories = group["Calories"]        # 2. 집계 대상 열 고르기
result = calories.mean()            # 3. 평균 계산
print(result)
result = result.round(1)            # 4. 반올림
print("Duration별 Calories 평균")
print(result)
""")),
    reveal("predict",
        text("45분 기록은 340.0과 352.24, 60분은 409.1, 479.0, 250.7, 120분은 282.4 하나예요. 묶음마다 평균을 손으로 계산해 보세요.")),
    reveal("result",
        code("""
group = df.groupby("Duration")
print(type(group))
calories = group["Calories"]
print(type(calories))
""", run="shared", caption="1~2. 아직 계산 전인 객체"),
        code("""
result = calories.mean()
print(result)
""", run="shared", caption="3. 평균"),
        code("""
result = result.round(1)
print("Duration별 Calories 평균")
print(result)
""", run="shared", caption="4. 반올림하고 문제의 형식으로 출력")),
    reveal("explain",
        text("45분은 (340.0 + 352.24) ÷ 2 = 346.12 → 346.1, 60분은 (409.1 + 479.0 + 250.7) ÷ 3 = 379.6, 120분은 282.4 그대로예요. 손으로 계산한 값과 같은지 확인하세요."),
        text("익숙해지면 네 줄을 한 줄로 이어 쓸 수 있어요. 점(.)으로 이어 쓸 수 있는 것은 앞 단계가 돌려준 객체에 다음 기능이 있기 때문이에요."),
        code("print(df.groupby(\"Duration\")[\"Calories\"].mean().round(1))", run="isolated", caption="한 줄로 쓰기"),
        note("print(group)처럼 계산 전 묶음을 출력하면 표 대신 <pandas.core.groupby… object at 0x…> 같은 객체 이름이 나와요. 오류가 아니라 아직 집계 함수를 부르지 않았다는 뜻이에요.", tone="warn")),
)

step7 = step("7단계. 상관계수 계산 및 해석", [r"\.\s*corr\s*\("],
    reveal("think",
        text("운동 시간이 길수록 칼로리도 커지는지(또는 작아지는지)를 숫자 하나로 나타내는 것이 상관계수예요. 450분 기록 하나가 이 숫자에 얼마나 영향을 줄까요? 바꾸기 전과 후를 비교하려면 무엇이 필요할까요?")),
    reveal("concept",
        text("피어슨 상관계수는 -1부터 1 사이 값이에요. 1에 가까우면 한쪽이 커질 때 다른 쪽도 커지는 직선 관계, -1에 가까우면 반대 방향, 0에 가까우면 직선 관계가 거의 없다는 뜻이에요. 보통 절댓값 0.3 아래는 약함, 0.3~0.7은 보통, 0.7 이상은 강함으로 읽어요."),
        text("df[\"Duration\"].corr(df[\"Calories\"])는 두 열의 상관계수를 소수 하나로 돌려줘요. 계산 과정은 06에서 손으로 따라가 볼 수 있어요. Python 기본 함수 round(값, 2)는 소수 둘째 자리로 반올림해요."),
        note("상관계수는 계산 과정에 평균에서 떨어진 거리를 곱하기 때문에, 다른 값과 동떨어진 값(이상값) 하나가 결과를 크게 흔들 수 있어요.")),
    reveal("compare",
        code("SELECT CORR(Duration, Calories) FROM workout;   -- PostgreSQL·Oracle", language="sql"),
        text("MariaDB·MySQL에는 CORR 함수가 없어서 합계와 제곱합으로 공식을 직접 써야 해요. 대응 함수가 없는 경우라 06의 계산 과정을 보고 원리부터 이해하는 편이 좋아요.")),
    reveal("code",
        code("""
corr = df["Duration"].corr(df["Calories"])
print(corr)
print("Duration-Calories 상관계수:", round(corr, 2))
""")),
    reveal("result",
        code("""
corr = df["Duration"].corr(df["Calories"])
print(corr)
print("Duration-Calories 상관계수:", round(corr, 2))
""", run="shared"),
        code("""
before = df.drop_duplicates().dropna(subset=["Date"]).copy()   # 3단계를 하지 않은 표
before["Calories"] = before["Calories"].fillna(before["Calories"].mean())
print(before[["Duration", "Calories"]])
print("450분 그대로:", round(before["Duration"].corr(before["Calories"]), 2))
""", run="starter", caption="비교: 450분을 바꾸지 않았다면")),
    reveal("explain",
        text("450분을 그대로 두면 -0.4(소수 둘째 자리까지 쓰면 -0.40, round는 끝의 0을 보여 주지 않아요), 120으로 바꾸면 -0.34예요. 둘 다 약하거나 보통 정도의 음의 상관이고, 450분 기록 하나가 음의 관계를 더 강해 보이게 만들었어요. 데이터가 6행뿐이라 한 행의 영향이 커요."),
        text("그래서 분석 결과를 말할 때는 '450분을 120분으로 맞춘 뒤의 상관계수는 -0.34'처럼 어떤 정리를 했는지 근거를 함께 적어요. 정리 방법을 바꾸면 결론의 숫자도 바뀌기 때문이에요."),
        note("print(\"…:\", corr.round(2))처럼 쓰면 오류가 나요. corr()이 돌려준 것은 Series가 아니라 소수 하나(float)라서 .round 기능이 없어요. 기본 함수 round(corr, 2)를 써요.", tone="warn")),
)

implement = {"key": "implement", "blocks": [
    text("한 단계씩 열어 보세요. 단계 안의 힌트는 '다음 힌트' 버튼으로 하나씩 열려요. 먼저 생각해 보고, 막힐 때만 다음 힌트를 여세요."),
], "steps": [step1, step2, step3, step4, step5, step6, step7]}

trace = {"key": "trace", "blocks": [
    table(["단계", "행 수", "바뀐 것"], [
        ["원본", "8", "-"],
        ["1. 중복 제거", "7", "3번 행 삭제 (2번 행과 같음)"],
        ["2. Date 빈 행 제거", "6", "5번 행 삭제"],
        ["3. Duration 상한", "6", "4번 행 Duration 450 → 120"],
        ["4. Calories 채우기", "6", "6번 행 Calories NaN → 352.24"],
    ], caption="정리 단계마다 표가 어떻게 바뀌었는지"),
    text("상관계수가 만들어지는 과정을 손으로 따라가 봐요. 두 열 각각 평균과의 차이(dx, dy)를 구해 곱한 값을 더하고, 각 차이의 제곱합으로 나눠요. 곱이 음수인 행이 많을수록 상관계수가 음수가 돼요."),
    code("""
x = df["Duration"]
y = df["Calories"]
dx = x - x.mean()
dy = y - y.mean()
print(pd.DataFrame({"Duration": x, "dx": dx.round(2), "Calories": y, "dy": dy.round(2), "dx*dy": (dx * dy).round(2)}))
r = (dx * dy).sum() / (((dx ** 2).sum() * (dy ** 2).sum()) ** 0.5)
print(round(r, 4), round(x.corr(y), 4))
""", run="isolated", caption="공식으로 직접 계산한 값과 corr()의 값 비교"),
    text("Duration이 가장 긴 4번 행(120분)은 dx가 가장 크고 dy가 음수라 dx*dy가 크게 음수예요. 이 한 행이 상관계수를 음수 쪽으로 끌어당기는 것이 보여요. 450분이었다면 dx가 훨씬 커져 그 힘이 더 컸을 거예요."),
    text("6번 행은 dy가 0이에요. 빈 칸을 평균으로 채웠기 때문에 평균과의 차이가 없어서, 이 행은 상관계수의 분자에 아무 영향을 주지 않아요. (-0.0은 아주 작은 음수를 반올림한 모양이에요.)"),
]}

verify = {"key": "verify", "blocks": [
    text("단계마다 넣은 확인용 print는 학습에 필요했지만, 채점 비교에서는 예상 출력과 달라지는 원인이 돼요. 제출 전에는 확인용 print 줄 앞에 #을 붙이거나 지우고, 아래 세 가지만 출력하세요."),
    code("""
print("정리 뒤 행 수:", len(df))
print("Duration별 Calories 평균")
print(df.groupby("Duration")["Calories"].mean().round(1))
print("Duration-Calories 상관계수:", round(df["Duration"].corr(df["Calories"]), 2))
""", run="shared", caption="최종 제출용 출력"),
    items(
        "첫 줄의 행 수가 6인가? 7이면 1단계의 df =, 5이면 2단계의 subset을 확인해요.",
        "45분 평균이 346.1인가? 다르면 평균을 2단계 뒤에 계산했는지 확인해요.",
        "120 줄이 있는가? 450이 보이면 3단계가 반영되지 않은 거예요.",
        "상관계수가 -0.34인가? -0.40이면 3단계를, 다른 값이면 4단계의 평균을 확인해요.",
        "아래 '예상 결과 확인'과 글자·공백까지 같은가? 끝의 빈 줄은 상관없어요.",
    ),
]}

basic_solution = """
import pandas as pd

df = pd.DataFrame({
    "Duration": [60, 60, 45, 45, 450, 60, 45, 60],
    "Date": ["2020/12/01", "2020/12/02", "2020/12/03", "2020/12/03", "2020/12/04", None, "2020/12/06", "2020/12/07"],
    "Pulse": [110, 117, 103, 103, 109, 102, 100, 98],
    "Maxpulse": [130, 145, 135, 135, 175, 127, 120, 120],
    "Calories": [409.1, 479.0, 340.0, 340.0, 282.4, 300.0, None, 250.7],
})

# 1. 중복 행 제거
df = df.drop_duplicates()
# 2. Date가 빈 행 제거
df = df.dropna(subset=["Date"])
# 3. 120분이 넘으면 120분으로
condition = df["Duration"] > 120
df.loc[condition, "Duration"] = 120
# 4. Calories 빈 값을 평균으로
avg = df["Calories"].mean()
df["Calories"] = df["Calories"].fillna(avg)

# 요약 출력
print("정리 뒤 행 수:", len(df))
group = df.groupby("Duration")
result = group["Calories"].mean().round(1)
print("Duration별 Calories 평균")
print(result)
corr = df["Duration"].corr(df["Calories"])
print("Duration-Calories 상관계수:", round(corr, 2))
"""

short_solution = """
import pandas as pd

df = pd.DataFrame({
    "Duration": [60, 60, 45, 45, 450, 60, 45, 60],
    "Date": ["2020/12/01", "2020/12/02", "2020/12/03", "2020/12/03", "2020/12/04", None, "2020/12/06", "2020/12/07"],
    "Pulse": [110, 117, 103, 103, 109, 102, 100, 98],
    "Maxpulse": [130, 145, 135, 135, 175, 127, 120, 120],
    "Calories": [409.1, 479.0, 340.0, 340.0, 282.4, 300.0, None, 250.7],
})

df = df.drop_duplicates().dropna(subset=["Date"]).copy()
df["Duration"] = df["Duration"].clip(upper=120)
df["Calories"] = df["Calories"].fillna(df["Calories"].mean())

print("정리 뒤 행 수:", len(df))
print("Duration별 Calories 평균")
print(df.groupby("Duration")["Calories"].mean().round(1))
print("Duration-Calories 상관계수:", round(df["Duration"].corr(df["Calories"]), 2))
"""

solution = {"key": "solution", "title": "08. 전체 정답 코드 (직접 풀어 본 뒤 여세요)", "blocks": [
    code(basic_solution, run="fresh", caption="기본 코드: 단계마다 한 줄씩, 중간 변수를 두어 읽기 쉬운 형태"),
    code(short_solution, run="fresh", caption="간결한 코드: 이어 쓰기와 clip을 쓴 형태"),
    table(["", "기본 코드", "간결한 코드"], [
        ["장점", "단계마다 중간 결과를 print로 확인하기 쉬워요", "짧고, 정리 흐름이 한눈에 보여요"],
        ["단점", "줄이 길어요", "중간 결과를 보려면 다시 나눠야 해요"],
        ["눈여겨볼 점", "loc로 조건 칸만 바꿔요", "이어 쓴 뒤 .copy()로 독립된 표를 만들고 열을 바꿔요"],
    ]),
    note("간결한 코드의 .copy()는 이어 쓴 결과를 독립된 새 표로 만들어, 다음 줄에서 열을 바꿀 때 pandas가 사본 경고(SettingWithCopyWarning)를 내지 않게 해요."),
]}

summary = {"key": "summary", "blocks": [
    table(["문법·함수", "사용 목적", "기본 사용법", "돌려주는 값", "주의사항", "SQL"], [
        ["print(df) / df.info()", "표와 열 정보 확인", "df.info()", "info()는 None", "info()는 print로 감싸지 않음", "SELECT *"],
        ["duplicated", "중복 행 표시", "df.duplicated(keep=False)", "True/False Series", "keep 기본값은 first", "GROUP BY … HAVING COUNT(*) > 1"],
        ["drop_duplicates", "중복 행 제거", "df = df.drop_duplicates()", "새 DataFrame", "df =로 다시 담기", "DISTINCT"],
        ["isna", "빈 값 확인", "df[\"Date\"].isna()", "True/False Series", "== None은 쓰지 않음", "IS NULL"],
        ["dropna", "빈 값이 있는 행 제거", "df.dropna(subset=[\"Date\"])", "새 DataFrame", "subset 없으면 모든 열 기준", "DELETE … WHERE … IS NULL"],
        ["loc", "조건 칸 고르기·바꾸기", "df.loc[조건, \"열\"] = 값", "없음 (df를 바꿈)", "대괄호 두 번 이어 쓰지 않기", "UPDATE … SET … WHERE"],
        ["mean", "평균", "df[\"Calories\"].mean()", "float", "NaN은 빼고 계산", "AVG"],
        ["fillna", "빈 값 채우기", "df[\"열\"] = df[\"열\"].fillna(값)", "새 Series", "열에 다시 담기", "COALESCE"],
        ["len", "행 수", "len(df)", "int", "df.count()는 열별 개수", "COUNT(*)"],
        ["groupby", "그룹별 집계", "df.groupby(\"열\")[\"열\"].mean()", "Series (index = 그룹 값)", "집계 전에는 객체 이름만 나옴", "GROUP BY"],
        ["round", "반올림", "결과.round(1) / round(값, 2)", "Series / float", "float에는 round(값, 2)", "ROUND"],
        ["corr", "상관계수", "df[\"A\"].corr(df[\"B\"])", "float", "이상값에 민감", "CORR (일부 DB)"],
    ]),
]}

practice = {"key": "practice", "blocks": [
    items(
        "2단계와 4단계의 순서를 바꾸면 결과의 어느 숫자가 달라질까요? 왜 그럴까요?",
        "1단계의 df = 를 빼고 실행하면 첫 줄의 행 수는 몇이 될까요?",
        "3단계를 clip으로 바꿔 쓸 수 있나요? 결과가 같은지 실행해 확인해 보세요.",
        "상관계수 -0.34를 다른 사람에게 설명한다면 어떤 정리를 했는지 한 문장으로 말해 보세요.",
    ),
    table(["수준", "응용문제"], [
        ["기초", "상한을 120분이 아니라 90분으로 바꾸면 Duration별 평균 표와 상관계수가 어떻게 바뀔까요?"],
        ["중간", "같은 정리 뒤에 Duration별 Pulse 평균도 함께 출력해 보세요. (힌트: 열 이름 목록 [[\"Calories\", \"Pulse\"]])"],
        ["심화", "Duration을 바꾸지 않고 450분 행만 지운 경우와, 120분으로 바꾼 경우의 상관계수를 나란히 출력하고 어느 쪽이 더 타당한지 근거를 적어 보세요."],
    ]),
    text("기초 응용의 정답을 직접 실행해 본 뒤 아래와 비교해 보세요."),
    code("""
df = df.drop_duplicates().dropna(subset=["Date"]).copy()
df["Duration"] = df["Duration"].clip(upper=90)
df["Calories"] = df["Calories"].fillna(df["Calories"].mean())
print(df.groupby("Duration")["Calories"].mean().round(1))
print(round(df["Duration"].corr(df["Calories"]), 2))
""", run="starter", caption="기초 응용 확인용"),
]}


def build():
    problem = load_problem(PROBLEM_ID)
    guide = {
        "problem_id": PROBLEM_ID,
        "style": ["pandas_sql", "statistics"],
        "runtime": "browser",
        "verified_with": "Python 3.13, pandas 2.3.3, numpy 2.2.5 (사이트 실행기 Pyodide 0.29.3과 같은 버전)에서 실행해 확인했어요.",
        "sections": [analysis, concepts, inspect, plan, implement, trace, verify, solution, summary, practice],
    }
    run_guide(guide, problem["starter_code"], fill=True)
    expected = problem["expected_output"].rstrip()
    # 최종 출력과 두 정답 코드가 문제의 예상 출력과 같은지 확인합니다.
    for block in verify["blocks"] + solution["blocks"]:
        if block.get("run") and block["output"] != expected:
            raise SystemExit(f"예상 출력과 다른 결과\n{block['output']}")
    check_guide("build", guide, problem_id=PROBLEM_ID)
    path = guide_path(PROBLEM_ID)
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(guide, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"저장: {path}")


if __name__ == "__main__":
    build()
