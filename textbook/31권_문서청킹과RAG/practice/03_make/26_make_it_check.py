# 31권 · 7 실습 26 확인 스크립트: my_rag.py의 build_messages(question, results)를 검사합니다
# 사용법: py 26_make_it_check.py [my_rag.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
# LLM을 부르지 않고 만든 메시지만 검사하므로 Ollama가 꺼져 있어도 됩니다.
import importlib.util
import sys
from pathlib import Path

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_rag.py"
results = [
    (0.81, {"text": "소켓 접촉 저항 100 mΩ 이내", "metadata": {"page": 4}}),
    (0.66, {"text": "주간 점검에서 소켓 접촉 저항 측정", "metadata": {"page": 3}}),
]

mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_rag", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
has = mod is not None and hasattr(mod, "build_messages")
checks = [("my_rag.py에 build_messages 함수가 있음", has)]
if has:
    m = mod.build_messages("저항 기준은?", results)
    m0 = mod.build_messages("가격은?", [])
    ok_shape = isinstance(m, list) and len(m) == 2 and [x.get("role") for x in m] == ["system", "user"]
    sys_text = m[0]["content"] if ok_shape else ""
    user_text = m[1]["content"] if ok_shape else ""
    checks += [
        ("system과 user 메시지 두 개를 차례로", ok_shape),
        ("system에 '문서에서 찾을 수 없습니다' 규칙", "문서에서 찾을 수 없습니다" in sys_text),
        ("user에 [p.4] 소켓 접촉 저항 100 mΩ 이내", "[p.4] 소켓 접촉 저항 100 mΩ 이내" in user_text),
        ("점수 높은 문서가 먼저", user_text.find("[p.4]") != -1 and user_text.find("[p.4]") < user_text.find("[p.3]")),
        ("질문이 문서 뒤에", user_text.rfind("저항 기준은?") > user_text.find("[p.3]") > -1),
        ("검색 결과가 없으면 None", m0 is None),
    ]
for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) and has else "아직: X 표시된 항목을 확인하세요")
