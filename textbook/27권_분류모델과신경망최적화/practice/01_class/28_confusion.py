# 27권 · 6 실습 28 혼동 행렬, 정밀도, 재현율
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, confusion_matrix, f1_score, precision_score, recall_score
from movie_prep import split_like

X_train, X_test, y_train, y_test, prep, test_df = split_like()
clf = LogisticRegression().fit(X_train, y_train)     # scikit-learn의 분류 모델(sigmoid 뉴런 1개와 같은 모양)
prob = clf.predict_proba(X_test)[:, 1]               # 좋아요(1)일 확률

for th in [0.5, 0.6]:
    pred = (prob >= th).astype(int)
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    print(f"기준값 {th}")
    print(f"  혼동 행렬  TN {tn:4d}  FP {fp:4d}")
    print(f"             FN {fn:4d}  TP {tp:4d}")
    print(f"  정확도 {accuracy_score(y_test, pred):.4f}  정밀도 {precision_score(y_test, pred):.4f}"
          f"  재현율 {recall_score(y_test, pred):.4f}  F1 {f1_score(y_test, pred):.4f}")
