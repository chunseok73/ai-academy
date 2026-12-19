# 30권 · 7 실습 16 확인 스크립트: my_search.py의 search(query_vec, docs, k, filter, threshold)를 검사합니다
# 사용법: py 16_make_it_check.py [my_search.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
# 임베딩 모델 없이 작은 벡터로 검사하므로 Ollama가 꺼져 있어도 됩니다.
import importlib.util
import sys
from pathlib import Path

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_search.py"
docs = [
    {"text": "A", "embedding": [1.0, 0.0], "metadata": {"author": "kim"}},
    {"text": "B", "embedding": [0.6, 0.8], "metadata": {"author": "lee", "type": "blog"}},
    {"text": "C", "embedding": [0.0, 2.0], "metadata": {"author": "lee"}},
    {"text": "D", "embedding": [3.0, 3.0], "metadata": {}},
]
q = [2.0, 0.0]

mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_search", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
has = mod is not None and hasattr(mod, "search")


def run(*args, **kw):
    try:
        r = mod.search(*args, **kw)
        return [(round(s, 3), t) for s, t in r]
    except Exception as e:
        return type(e).__name__


checks = [("my_search.py에 search 함수가 있음", has)]
if has:
    checks += [
        ("점수 높은 순으로 k개 (길이가 달라도 코사인)", run(q, docs, k=2) == [(1.0, "A"), (0.707, "D")]),
        ("k를 주지 않으면 3개", run(q, docs) == [(1.0, "A"), (0.707, "D"), (0.6, "B")]),
        ("filter의 키와 값이 모두 같은 문서만", run(q, docs, k=5, filter={"author": "lee"}) == [(0.6, "B"), (0.0, "C")]),
        ("filter 두 개", run(q, docs, k=5, filter={"author": "lee", "type": "blog"}) == [(0.6, "B")]),
        ("threshold 이상만", run(q, docs, k=5, threshold=0.65) == [(1.0, "A"), (0.707, "D")]),
        ("docs를 바꾸지 않음", [d["text"] for d in docs] == ["A", "B", "C", "D"]),
    ]
for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) and has else "아직: X 표시된 항목을 확인하세요")
