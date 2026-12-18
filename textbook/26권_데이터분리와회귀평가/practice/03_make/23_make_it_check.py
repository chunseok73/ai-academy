# 26권 · 6 실습 23 확인 스크립트: my_eval.py의 split, scores를 검사합니다
# 사용법: py 23_make_it_check.py [my_eval.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
import importlib.util
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_eval.py"
df = pd.read_csv(here.parent / "data" / "movies_dataset.csv")
X = df[["year"]].values
y = df["rating"].values

mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_eval", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

checks = []
has_split = mod is not None and hasattr(mod, "split")
has_scores = mod is not None and hasattr(mod, "scores")
checks.append(("my_eval.py에 split, scores 함수가 있음", has_split and has_scores))
parts = mod.split(X, y) if has_split else None
ref = train_test_split(X, y, test_size=0.2, random_state=42)
checks.append(("split이 네 개를 돌려주고 학습 14092행, 시험 3524행",
               parts is not None and len(parts) == 4 and len(parts[0]) == 14092 and len(parts[1]) == 3524))
checks.append(("test_size=0.2, random_state=42와 같은 행으로 나눔",
               parts is not None and len(parts) == 4 and all(np.array_equal(a, b) for a, b in zip(parts, ref))))
yt, yp = ref[3], np.full(len(ref[3]), ref[2].mean())
s = mod.scores(yt, yp) if has_scores else {}
want = {"mae": mean_absolute_error(yt, yp), "mse": mean_squared_error(yt, yp),
        "rmse": np.sqrt(mean_squared_error(yt, yp)), "r2": r2_score(yt, yp)}
for k in ["mae", "mse", "rmse", "r2"]:
    checks.append((f"scores의 {k}가 scikit-learn과 같음", k in s and np.isclose(s[k], want[k])))

for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) else "아직: X 표시된 항목을 확인하세요")
