# 28권 · 6 실습 43 확인 스크립트: my_recommend.py의 group_top(df, age, gender, k)를 검사합니다
# 사용법: py 43_make_it_check.py [my_recommend.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
import importlib.util
import sys
from pathlib import Path

import pandas as pd

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_recommend.py"
df = pd.read_csv(here.parent / "data" / "movies_dataset.csv")


def ref(df, age, gender, k=5):
    g = df[(df["user_age"] == age) & (df["user_gender"] == gender)]
    t = g.groupby("title")["like"].agg(["mean", "count"])
    t = t[t["count"] >= 10].reset_index().sort_values(["mean", "title"], ascending=[False, True])
    return t["title"].head(k).tolist()


mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_recommend", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
has = mod is not None and hasattr(mod, "group_top")
checks = [("my_recommend.py에 group_top(df, age, gender, k) 함수가 있음", has)]
cases = [("20대", "M", 5), ("50대이상", "F", 3), ("10대", "F", 7)]
for age, gender, k in cases:
    got = mod.group_top(df.copy(), age, gender, k) if has else None
    checks.append((f"{age} {gender} TOP {k}가 맞음", got == ref(df, age, gender, k)))
got = mod.group_top(df.copy(), "20대", "M", 5) if has else None
checks.append(("돌려준 값이 제목(str)의 목록", isinstance(got, list) and all(isinstance(t, str) for t in got)))

for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) else "아직: X 표시된 항목을 확인하세요")
