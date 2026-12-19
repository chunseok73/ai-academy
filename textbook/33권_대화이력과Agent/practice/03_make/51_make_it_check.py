# 33권 · 7 실습 51 확인 스크립트: my_tools.py의 run_tool_calls(tool_calls, functions)를 검사합니다
# 사용법: py 51_make_it_check.py [my_tools.py가 있는 폴더]  (안 주면 이 파일 옆 폴더)
# LLM을 부르지 않고 가짜 tool_call로 검사하므로 Ollama가 꺼져 있어도 됩니다.
import importlib.util
import json
import sys
from pathlib import Path

here = Path(__file__).parent
folder = Path(sys.argv[1]) if len(sys.argv) > 1 else here
target = folder / "my_tools.py"
called = []


def fake_weather(city):
    called.append(city)
    return {"city": city, "temp": 8.1, "description": "구름 조금"}


def add(a, b):
    return a + b


calls = [
    {"id": "call_1", "function": {"name": "fake_weather", "arguments": json.dumps({"city": "Busan"})}},
    {"id": "call_2", "function": {"name": "add", "arguments": json.dumps({"a": 2, "b": 3})}},
    {"id": "call_3", "function": {"name": "rm_all", "arguments": "{}"}},
]

mod = None
if target.exists():
    spec = importlib.util.spec_from_file_location("my_tools", target)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
has = mod is not None and hasattr(mod, "run_tool_calls")
checks = [("my_tools.py에 run_tool_calls 함수가 있음", has)]
if has:
    out = mod.run_tool_calls(calls, {"fake_weather": fake_weather, "add": add})
    ok3 = isinstance(out, list) and len(out) == 3
    checks += [
        ("tool_call 3개 -> tool 메시지 3개", ok3),
        ("role은 tool, tool_call_id는 차례대로", ok3 and [m.get("role") for m in out] == ["tool"] * 3
         and [m.get("tool_call_id") for m in out] == ["call_1", "call_2", "call_3"]),
        ("arguments를 풀어 실제 함수를 실행 (city=Busan)", called == ["Busan"]),
        ("결과 content는 JSON 글이고 한글이 그대로", ok3 and "구름 조금" in out[0]["content"]
         and json.loads(out[0]["content"])["temp"] == 8.1),
        ("이름 붙은 인자로 실행 (add -> 5)", ok3 and json.loads(out[1]["content"]) == 5),
        ("없는 도구는 실행하지 않고 error", ok3 and json.loads(out[2]["content"]) == {"error": "unknown tool: rm_all"}),
        ("빈 목록이면 빈 목록", mod.run_tool_calls([], {}) == []),
    ]
for name, good in checks:
    print("O" if good else "X", name)
print("성공" if all(g for _, g in checks) and has else "아직: X 표시된 항목을 확인하세요")
