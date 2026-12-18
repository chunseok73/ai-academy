# 25권 · 6 실습 12 확인 스크립트: my_prep.py의 prepare(df)를 검사합니다
# 사용법: py 12_make_it_check.py [my_prep.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
import importlib.util
import json
import sys
from pathlib import Path

import pandas as pd

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_prep.py"
df = pd.read_csv(here.parent / "data" / "movies_dataset.csv")

checks = []
X = y = prep = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_prep", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    if hasattr(mod, "prepare"):
        X, y, prep = mod.prepare(df.copy())
checks.append(("my_prep.py에 prepare(df) 함수가 있음", X is not None))
ok = X is not None
checks.append(("X 모양이 (17616, 4)", ok and getattr(X, "shape", None) == (17616, 4)))
ok2 = ok and getattr(X, "shape", None) == (17616, 4)
checks.append(("1열 장르 0~9, 2열 나이 1~5, 3열 성별 0/1",
               ok2 and X[:, 0].min() == 0 and X[:, 0].max() == 9 and X[:, 1].min() == 1
               and X[:, 1].max() == 5 and set(X[:, 2]) == {0, 1}))
checks.append(("4열 연도가 0~1로 정규화", ok2 and X[:, 3].min() == 0 and X[:, 3].max() == 1))
checks.append(("남성(M)이 1", ok2 and (X[:, 2] == (df["user_gender"] == "M")).all()))
checks.append(("y가 rating 열", ok and list(y) == df["rating"].tolist()))
keys = {"genre_map", "age_map", "year_min", "year_max"}
try:
    saved = ok and keys <= set(prep) and json.loads(json.dumps(prep)) == prep
except TypeError:
    saved = False
checks.append(("prep에 네 가지 정보가 있고 json으로 저장 가능", bool(saved)))

for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) else "아직: X 표시된 항목을 확인하세요")
