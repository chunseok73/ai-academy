"""머신러닝 시범 문제 '분류 지표 직접 계산하기'(6.2.3-book-27-33)의 단계 학습 도움을 만듭니다.

  python tools/study_guide/build_6.2.3-book-27-33.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from blocks import build_and_save, code, items, note, reveal, step, table, text  # noqa: E402

PROBLEM_ID = "6.2.3-book-27-33"
Y_TRUE = [1, 1, 1, 1, 0, 0, 0, 0, 1, 0]
PROB = [0.9, 0.7, 0.4, 0.6, 0.2, 0.55, 0.1, 0.65, 0.8, 0.45]


def cell(t, p):
    return {(1, 1): "TP", (0, 1): "FP", (1, 0): "FN", (0, 0): "TN"}[(t, p)]


def row_table(threshold):
    rows = []
    for i, (t, pr) in enumerate(zip(Y_TRUE, PROB)):
        p = int(pr >= threshold)
        rows.append([str(i), str(t), str(pr), str(p), cell(t, p)])
    return rows


analysis = {"key": "analysis", "blocks": [
    text("머신러닝의 흐름은 '문제 정의 → 데이터 준비 → 입력(X)과 정답(y) 나누기 → 학습·평가 데이터 분리 → 모델 학습 → 예측 → 평가 → 해석'이에요. 이 문제는 마지막 '평가' 단계만 떼어 낸 것이라, 모델 없이 정답(y_true)과 모델이 낸 확률(prob)만 주어져요."),
    table(["", "내용"], [
        ["주어진 것", "정답 10개(1 또는 0), 모델이 예측한 '1일 확률' 10개"],
        ["이미 된 것", "확률 0.5 이상을 1로 바꾼 예측(pred), 혼동 행렬 네 칸 세기, 정확도"],
        ["고칠 것", "정밀도와 재현율 공식 두 줄"],
        ["출력", "네 칸의 개수와 세 지표(소수 둘째 자리)"],
    ], caption="요구사항 정리"),
    text("빈칸 문제라 시작 코드는 실행돼요. 그래서 먼저 그대로 실행해 지금 숫자를 보고, 네 칸 개수가 맞는지 손으로 검산한 뒤, 틀린 두 공식을 고치는 순서로 가요."),
    code("TP FP FN TN: 4 2 1 3\n정확도 0.70  정밀도 0.67  재현율 0.80", language="text", caption="문제에서 요구한 최종 출력"),
]}

concepts = {"key": "concepts", "blocks": [
    table(["", "예측 1", "예측 0"], [
        ["정답 1", "TP (맞게 1이라고 함)", "FN (1인데 0이라고 놓침)"],
        ["정답 0", "FP (0인데 1이라고 잘못 경보)", "TN (맞게 0이라고 함)"],
    ], caption="혼동 행렬: 정답과 예측의 조합 네 칸"),
    table(["지표", "질문", "공식"], [
        ["정확도", "전체 중 몇 개를 맞혔나?", "(TP + TN) ÷ 전체"],
        ["정밀도", "1이라고 예측한 것 중 진짜 1은 얼마나?", "TP ÷ (TP + FP)"],
        ["재현율", "진짜 1 중에서 1이라고 찾아낸 것은 얼마나?", "TP ÷ (TP + FN)"],
    ]),
    text("정밀도와 재현율은 분모가 달라요. 정밀도는 혼동 행렬의 '예측 1' 열을, 재현율은 '정답 1' 행을 분모로 써요. 스팸 필터라면 정상 메일을 스팸으로 잘못 거르지 않는 것(정밀도)이, 질병 검사라면 환자를 놓치지 않는 것(재현율)이 더 중요해요."),
    text("NumPy에서 (pred == 1) & (y_true == 1)은 칸마다 True/False인 배열을 만들고, np.sum은 True를 1로 세요. SQL의 SUM(CASE WHEN pred = 1 AND y = 1 THEN 1 ELSE 0 END)과 같은 계산이에요. 배열끼리 조건을 이을 때는 and가 아니라 &를 쓰고, 각 조건을 괄호로 감싸요."),
]}

inspect = {"key": "inspect", "title": "03. 시작 코드를 그대로 실행해 보기 (0단계)", "blocks": [
    code("""
print("TP FP FN TN:", tp, fp, fn, tn)
print(f"정확도 {accuracy:.2f}  정밀도 {precision:.2f}  재현율 {recall:.2f}")
""", run="shared", caption="시작 코드의 출력"),
    text("네 칸과 정확도는 예상 출력과 같고, 정밀도(0.57)와 재현율(0.40)만 달라요. 고칠 곳이 두 줄로 좁혀졌어요. 이렇게 '어디까지 맞고 어디부터 다른지'를 먼저 확인하면 고칠 범위가 분명해져요."),
    code("""
print(y_true.shape, prob.shape, pred.shape)
print(pred)
print(type(tp), tp)
""", run="shared", caption="배열 모양과 예측값 확인"),
    text("세 배열 모두 값 10개예요. pred는 확률을 0.5 기준으로 바꾼 0/1 배열이에요. tp 같은 개수는 NumPy 정수라 그대로 계산에 쓸 수 있어요."),
]}

plan = {"key": "plan", "blocks": [
    items(
        "확률이 0/1 예측으로 어떻게 바뀌었는지 확인한다.",
        "네 칸(TP, FP, FN, TN) 개수를 손으로 세어 코드 결과와 맞춰 본다.",
        "정밀도의 분모를 '예측이 1인 것 전체(TP + FP)'로 고친다.",
        "재현율의 분모를 '정답이 1인 것 전체(TP + FN)'로 고친다.",
        "기준값 0.5를 바꾸면 두 지표가 어떻게 움직이는지 보고 해석한다.",
        ordered=True,
    ),
]}

step1 = step("1단계. 확률을 0/1 예측으로 바꾸는 과정 보기", [],
    reveal("think",
        text("모델은 '1일 확률'을 내놓아요. 이것을 1 또는 0으로 정하려면 기준이 필요해요. 시작 코드의 기준은 얼마이고, 0.5와 똑같은 확률은 어느 쪽이 될까요?")),
    reveal("concept",
        text("prob >= 0.5는 칸마다 True/False 배열을 만들고, .astype(int)가 True를 1, False를 0으로 바꿔요. 이 기준값을 임계값(threshold)이라고 해요. 같은 모델이라도 임계값에 따라 예측과 지표가 달라져요.")),
    reveal("result",
        code("""
print(prob >= 0.5)
print((prob >= 0.5).astype(int))
""", run="shared")),
    reveal("explain",
        text("0.4와 0.2, 0.1, 0.45는 0, 나머지는 1이 됐어요. 06의 표에서 행마다 어떤 칸(TP·FP·FN·TN)에 들어가는지 확인할 수 있어요.")),
)

step2 = step("2단계. 혼동 행렬 네 칸 검산하기", [],
    reveal("think",
        text("TP는 '예측 1이고 정답도 1'인 개수예요. 10개를 직접 세어 4가 맞는지 확인해 보세요. 조건 두 개를 동시에 만족하는 칸만 세려면 어떤 연산자가 필요할까요?")),
    reveal("concept",
        text("(pred == 1) & (y_true == 1)은 두 배열을 칸끼리 비교해 둘 다 True인 칸만 True로 만들어요. np.sum으로 True 개수를 세요. 네 칸을 모두 더하면 전체 개수 10이 되어야 해요. 이것이 가장 간단한 검산이에요.")),
    reveal("compare",
        code("""
SELECT SUM(CASE WHEN pred = 1 AND y = 1 THEN 1 ELSE 0 END) AS tp,
       SUM(CASE WHEN pred = 1 AND y = 0 THEN 1 ELSE 0 END) AS fp,
       SUM(CASE WHEN pred = 0 AND y = 1 THEN 1 ELSE 0 END) AS fn,
       SUM(CASE WHEN pred = 0 AND y = 0 THEN 1 ELSE 0 END) AS tn
FROM result;
""", language="sql")),
    reveal("result",
        code("""
print((pred == 1) & (y_true == 1))
print("네 칸 합계:", tp + fp + fn + tn)
""", run="shared")),
    reveal("explain",
        text("True가 4개(0, 1, 3, 8번)라 TP는 4이고, 네 칸 합계가 10이라 빠진 칸이 없어요. 정확도 (4 + 3) ÷ 10 = 0.70도 맞아요."),
        note("배열 조건을 and로 이으면 ValueError(The truth value of an array … is ambiguous)가 나요. 배열끼리는 &와 괄호를 써요.", tone="warn"),
        code("""
try:
    print(pred == 1 and y_true == 1)
except ValueError as error:
    print("ValueError:", error)
""", run="isolated", caption="잘못된 예: and로 이은 경우")),
)

step3 = step("3단계. 정밀도 분모 고치기", [r"tp\s*/\s*\(\s*tp\s*\+\s*fp\s*\)"],
    reveal("think",
        text("정밀도는 '1이라고 예측한 것 중 진짜 1의 비율'이에요. 1이라고 예측한 것은 몇 개이고, 혼동 행렬의 어느 두 칸을 더한 값일까요? 지금 코드의 tp + tn은 무엇을 더하고 있나요?")),
    reveal("concept",
        text("예측이 1인 칸은 TP와 FP예요. 그래서 정밀도 = TP ÷ (TP + FP)예요. 지금 코드는 TP + TN(맞힌 것 전체)으로 나눠서 의미가 다른 값이 됐어요.")),
    reveal("predict",
        text("TP 4, FP 2이면 정밀도는 4 ÷ 6이에요. 소수 둘째 자리로 얼마일까요?")),
    reveal("code",
        code("precision = tp / (tp + fp)            # 예측 1 중 정답 1")),
    reveal("result",
        code("""
precision = tp / (tp + fp)
print(round(precision, 2), int(tp + fp))
""", run="shared")),
    reveal("explain",
        text("4 ÷ 6 = 0.67이에요. 1이라고 예측한 6개 중 2개(5번, 7번)는 실제로 0이었어요.")),
)

step4 = step("4단계. 재현율 분모 고치기", [r"tp\s*/\s*\(\s*tp\s*\+\s*fn\s*\)"],
    reveal("think",
        text("재현율은 '진짜 1 중에서 1이라고 찾아낸 비율'이에요. 진짜 1은 모두 몇 개이고, 어느 두 칸을 더한 값일까요? 지금 코드의 len(y_true)는 무엇의 개수인가요?")),
    reveal("concept",
        text("정답이 1인 칸은 TP와 FN이에요. 그래서 재현율 = TP ÷ (TP + FN)이에요. len(y_true)는 0까지 포함한 전체 10개라서 분모가 너무 커졌어요.")),
    reveal("code",
        code("recall = tp / (tp + fn)               # 정답 1 중 예측 1")),
    reveal("result",
        code("""
recall = tp / (tp + fn)
print(round(recall, 2), int(tp + fn), int(np.sum(y_true == 1)))
print("TP FP FN TN:", tp, fp, fn, tn)
print(f"정확도 {accuracy:.2f}  정밀도 {precision:.2f}  재현율 {recall:.2f}")
""", run="shared")),
    reveal("explain",
        text("진짜 1은 5개(TP 4 + FN 1)이고 그중 4개를 찾아 0.80이에요. 놓친 하나는 확률 0.4였던 2번이에요. 마지막 두 줄이 예상 출력과 같아요."),
        text("f\"{값:.2f}\"는 소수 둘째 자리까지 보여 주는 형식이에요. 0.666…이 0.67로 반올림돼 보일 뿐, 변수 값 자체는 바뀌지 않아요.")),
)

step5 = step("5단계. 임계값을 바꿔 지표 해석하기", [],
    reveal("think",
        text("임계값을 0.5에서 0.7로 올리면 1이라고 예측하는 개수는 늘까요, 줄까요? 그러면 정밀도와 재현율은 각각 어떻게 움직일까요?")),
    reveal("concept",
        text("임계값을 올리면 확실한 것만 1이라고 하니 잘못된 경보(FP)가 줄어 정밀도가 오르고, 대신 놓치는 것(FN)이 늘어 재현율이 내려가요. 내리면 반대예요. 그래서 어떤 오류가 더 비싼지에 따라 임계값을 정해요.")),
    reveal("result",
        code("""
for threshold in [0.3, 0.5, 0.7]:
    p = (prob >= threshold).astype(int)
    tp_ = np.sum((p == 1) & (y_true == 1))
    fp_ = np.sum((p == 1) & (y_true == 0))
    fn_ = np.sum((p == 0) & (y_true == 1))
    print(threshold, "정밀도", round(tp_ / (tp_ + fp_), 2), "재현율", round(tp_ / (tp_ + fn_), 2))
""", run="isolated", caption="임계값별 정밀도와 재현율 (반복문은 확인용)")),
    reveal("explain",
        text("0.3이면 재현율이 1.0(놓친 것 없음)이지만 정밀도가 낮고, 0.7이면 정밀도가 1.0(잘못된 경보 없음)이지만 재현율이 낮아져요. 한 숫자만 보고 모델이 좋다고 말하지 않고, 어떤 기준에서 잰 값인지 함께 적어요.")),
)

implement = {"key": "implement", "blocks": [
    text("한 단계씩 열어 보세요. 1·2단계는 이미 있는 코드를 이해하고 검산하는 단계, 3·4단계가 고치는 단계예요."),
], "steps": [step1, step2, step3, step4, step5]}

trace = {"key": "trace", "blocks": [
    table(["번호", "정답 y_true", "확률 prob", "예측 pred (≥ 0.5)", "칸"], row_table(0.5),
          caption="행마다 예측과 혼동 행렬 칸 (임계값 0.5)"),
    table(["", "예측 1", "예측 0", "합계"], [
        ["정답 1", "TP 4", "FN 1", "5 ← 재현율 분모"],
        ["정답 0", "FP 2", "TN 3", "5"],
        ["합계", "6 ← 정밀도 분모", "4", "10 ← 정확도 분모"],
    ], caption="혼동 행렬과 세 지표의 분모"),
    text("세 지표는 분자가 비슷해 보여도 분모가 각각 표의 다른 줄이에요. 공식을 외우기보다 '무엇 중에서의 비율인가'를 이 표에서 찾는 습관을 들이면 정밀도와 재현율을 헷갈리지 않아요."),
]}

final_code = code("""
import numpy as np

y_true = np.array([1, 1, 1, 1, 0, 0, 0, 0, 1, 0])
prob = np.array([0.9, 0.7, 0.4, 0.6, 0.2, 0.55, 0.1, 0.65, 0.8, 0.45])
pred = (prob >= 0.5).astype(int)

tp = np.sum((pred == 1) & (y_true == 1))
fp = np.sum((pred == 1) & (y_true == 0))
fn = np.sum((pred == 0) & (y_true == 1))
tn = np.sum((pred == 0) & (y_true == 0))

accuracy = (tp + tn) / len(y_true)
precision = tp / (tp + fp)            # 예측 1 중 정답 1
recall = tp / (tp + fn)               # 정답 1 중 예측 1

print("TP FP FN TN:", tp, fp, fn, tn)
print(f"정확도 {accuracy:.2f}  정밀도 {precision:.2f}  재현율 {recall:.2f}")
""", run="fresh", caption="최종 제출용 (확인용 print를 뺀 상태)")

verify = {"key": "verify", "blocks": [
    final_code,
    items(
        "정밀도가 0.57인가? 분모가 tp + tn(맞힌 것 전체)으로 남아 있어요.",
        "재현율이 0.40인가? 분모가 len(y_true)(전체 10개)로 남아 있어요.",
        "정밀도와 재현율이 0.80, 0.67로 서로 바뀌었나? 두 분모의 FP와 FN이 뒤바뀌었어요.",
        "검산: 네 칸 합계 = 10, TP + FN = 정답 1의 개수(5), TP + FP = 예측 1의 개수(6).",
    ),
]}

named_solution = code("""
import numpy as np

y_true = np.array([1, 1, 1, 1, 0, 0, 0, 0, 1, 0])
prob = np.array([0.9, 0.7, 0.4, 0.6, 0.2, 0.55, 0.1, 0.65, 0.8, 0.45])
pred = (prob >= 0.5).astype(int)

tp = np.sum((pred == 1) & (y_true == 1))
fp = np.sum((pred == 1) & (y_true == 0))
fn = np.sum((pred == 0) & (y_true == 1))
tn = np.sum((pred == 0) & (y_true == 0))

predicted_positive = tp + fp          # 1이라고 예측한 개수
actual_positive = tp + fn             # 실제로 1인 개수

accuracy = (tp + tn) / len(y_true)
precision = tp / predicted_positive
recall = tp / actual_positive

print("TP FP FN TN:", tp, fp, fn, tn)
print(f"정확도 {accuracy:.2f}  정밀도 {precision:.2f}  재현율 {recall:.2f}")
""", run="fresh", caption="다른 방법: 분모에 이름을 붙여 뜻이 드러나게")

solution = {"key": "solution", "title": "08. 전체 정답 코드 (직접 풀어 본 뒤 여세요)", "blocks": [
    final_code, named_solution,
    table(["", "공식 그대로", "분모에 이름 붙이기"], [
        ["장점", "짧고 교재 공식과 같아요", "무엇 중에서의 비율인지 코드에 드러나요"],
        ["주의", "FP와 FN을 바꿔 쓰기 쉬워요", "변수가 두 개 늘어요"],
    ]),
    note("실무에서는 scikit-learn의 confusion_matrix, precision_score, recall_score로 같은 값을 구해요. 사이트 실행기에서는 이 문제를 numpy만으로 풀고, 원리를 이해한 뒤 라이브러리를 쓰면 결과를 검산할 수 있어요."),
]}

summary = {"key": "summary", "blocks": [
    table(["문법·개념", "사용 목적", "기본 사용법", "돌려주는 값", "주의사항"], [
        ["배열 >= 값", "기준으로 나누기", "prob >= 0.5", "bool 배열", "임계값에 따라 결과가 달라짐"],
        [".astype(int)", "True/False를 1/0으로", "(prob >= 0.5).astype(int)", "int 배열", "-"],
        ["&", "배열 조건 둘 다 참", "(pred == 1) & (y_true == 1)", "bool 배열", "and 쓰지 않기, 조건마다 괄호"],
        ["np.sum", "True 개수 세기", "np.sum(조건 배열)", "정수", "SQL의 SUM(CASE …)과 같음"],
        ["정확도", "전체 중 맞힌 비율", "(tp + tn) / 전체", "float", "한쪽이 많은 데이터에선 과대평가"],
        ["정밀도", "예측 1 중 진짜 1", "tp / (tp + fp)", "float", "FP가 비쌀 때 중요"],
        ["재현율", "진짜 1 중 찾아낸 것", "tp / (tp + fn)", "float", "FN이 비쌀 때 중요"],
        ["f\"{x:.2f}\"", "소수 둘째 자리 표시", "f\"{precision:.2f}\"", "str", "값은 그대로, 보이는 것만 반올림"],
    ]),
]}

practice = {"key": "practice", "blocks": [
    items(
        "모든 예측을 1로 하면 재현율은 얼마가 될까요? 그때 정밀도는요? 그래서 재현율 하나만 보면 안 되는 이유를 설명해 보세요.",
        "2번(확률 0.4)을 맞히려면 임계값을 얼마 이하로 내려야 할까요? 그러면 어떤 행이 새로 FP가 될까요?",
        "질병 검사 모델이라면 정밀도와 재현율 중 무엇을 더 중요하게 보겠어요?",
    ),
    table(["수준", "응용문제"], [
        ["기초", "임계값을 0.6으로 바꿔 네 칸과 세 지표를 구해 보세요."],
        ["중간", "정밀도와 재현율의 조화평균인 F1 = 2 × P × R ÷ (P + R)을 계산해 보세요."],
        ["심화", "임계값을 0.1부터 0.9까지 0.1씩 바꿔 F1이 가장 높은 임계값을 찾아보세요."],
    ]),
    code("""
p = (prob >= 0.6).astype(int)
tp_ = np.sum((p == 1) & (y_true == 1)); fp_ = np.sum((p == 1) & (y_true == 0))
fn_ = np.sum((p == 0) & (y_true == 1)); tn_ = np.sum((p == 0) & (y_true == 0))
print(tp_, fp_, fn_, tn_, round((tp_ + tn_) / 10, 2), round(tp_ / (tp_ + fp_), 2), round(tp_ / (tp_ + fn_), 2))
print("F1(임계값 0.5):", round(2 * precision * recall / (precision + recall), 2))
""", run="shared", caption="기초·중간 응용 확인용"),
]}


if __name__ == "__main__":
    build_and_save(
        PROBLEM_ID, ["ml", "statistics"],
        [analysis, concepts, inspect, plan, implement, trace, verify, solution, summary, practice],
        must_match_expected=[final_code, named_solution],
    )
