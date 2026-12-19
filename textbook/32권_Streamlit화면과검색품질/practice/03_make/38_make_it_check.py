# 32권 · 7 실습 38 확인 스크립트: my_rewrite.py의 rewrite_messages, rank_of를 검사합니다
# 사용법: py 38_make_it_check.py [my_rewrite.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
# LLM을 부르지 않고 함수만 검사하므로 Ollama가 꺼져 있어도 됩니다.
import importlib.util
import sys
from pathlib import Path

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_rewrite.py"
results = [
    (0.71, {"text": "운전 중에는 잼 발생 빈도를 확인", "metadata": {"page": 3}}),
    (0.69, {"text": "핸들러 잼(JAM) 반복 트레이 정렬 불량", "metadata": {"page": 4}}),
    (0.60, {"text": "핸들러 잼 조치: 진공 필터 청소", "metadata": {"page": 4}}),
]

mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_rewrite", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
has = mod is not None and hasattr(mod, "rewrite_messages") and hasattr(mod, "rank_of")
checks = [("my_rewrite.py에 rewrite_messages, rank_of 함수가 있음", has)]
if has:
    m = mod.rewrite_messages("설비가 너무 뜨거워요")
    ok_shape = isinstance(m, list) and len(m) == 2 and [x.get("role") for x in m] == ["system", "user"]
    sys_text = m[0]["content"] if ok_shape else ""
    checks += [
        ("system과 user 메시지 두 개를 차례로", ok_shape),
        ("system에 '기술 용어', '한 문장', '설명을 붙이지 말고'",
         all(w in sys_text for w in ("기술 용어", "한 문장", "설명을 붙이지 말고"))),
        ("user는 질문 그대로", ok_shape and m[1]["content"] == "설비가 너무 뜨거워요"),
        ("rank_of: '핸들러 잼'은 2위", mod.rank_of(results, "핸들러 잼") == 2),
        ("rank_of: '잼'은 1위", mod.rank_of(results, "잼") == 1),
        ("rank_of: 없으면 None", mod.rank_of(results, "칠러") is None),
        ("rank_of: 빈 목록이면 None", mod.rank_of([], "잼") is None),
    ]
for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) and has else "아직: X 표시된 항목을 확인하세요")
