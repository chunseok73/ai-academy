# 50권 · 10 실습 86 확인. 사용: py 86_fill_check.py [파일.py]
import importlib.util
import sys
from pathlib import Path

target = Path(sys.argv[1] if len(sys.argv) > 1 else "86_fill_voice.py").resolve()
print("확인할 파일:", target.name)
left = target.read_text(encoding="utf-8").count("____")
if left:
    print(f"✘ 아직 빈칸(____)이 {left}곳 남아 있습니다. 채운 뒤 다시 확인하세요.")
    sys.exit(1)
spec = importlib.util.spec_from_file_location("fill", target)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
checks = [
    ("take_json: ``` 표시와 앞뒤 글이 있어도 꺼냄",
     lambda: m.take_json('```json\n{"action": ["forward(1.0)"], "response": "네"}\n```') == {"action": ["forward(1.0)"], "response": "네"}),
    ("take_json: 작은따옴표(수업 예)도 읽음, JSON이 없으면 None",
     lambda: (m.take_json("{'action': [\"track('red')\"]}") == {"action": ["track('red')"]}, m.take_json("좋아요")) == (True, None)),
    ("call_parts('turn_left(90)') = ('turn_left', [90.0]), 'forward' = None",
     lambda: (m.call_parts("turn_left(90)"), m.call_parts("forward")) == (("turn_left", [90.0]), None)),
    ("call_parts: 숫자 자리에 코드면 None", lambda: m.call_parts("forward(print('x') or 1)") is None),
    ("meters_to_vector(1) = [0.2, 0.0, 0.0, 5.0] (수업 '앞으로 1미터 가')", lambda: m.meters_to_vector(1) == [0.2, 0.0, 0.0, 5.0]),
    ("degrees_to_vector(90) = [0.0, 0.0, 1.0, 1.57] (수업 '왼쪽으로 90도')", lambda: m.degrees_to_vector(90) == [0.0, 0.0, 1.0, 1.57]),
    ("has_wake: 나뉘어 온 두 조각을 이어 붙이면 찾음",
     lambda: (m.has_wake(bytes.fromhex("55aa5503")), m.has_wake(bytes.fromhex("55aa5503") + bytes.fromhex("00fb66"))) == (False, True)),
]
passed = 0
for name, f in checks:
    try:
        ok = bool(f())
    except Exception as e:
        ok, name = False, f"{name}  [{type(e).__name__}: {e}]"
    passed += ok
    print("✔" if ok else "✘", name)
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
