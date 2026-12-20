# 46권 · 10 실습 52 확인. 사용: py 52_fill_check.py [파일.py]
import importlib.util
import math
import sys
from pathlib import Path

target = Path(sys.argv[1] if len(sys.argv) > 1 else "52_fill_audio.py").resolve()
print("확인할 파일:", target.name)
left = target.read_text(encoding="utf-8").count("____")
if left:
    print(f"✘ 아직 빈칸(____)이 {left}곳 남아 있습니다. 채운 뒤 다시 확인하세요.")
    sys.exit(1)
spec = importlib.util.spec_from_file_location("fill", target)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
checks = [
    ("bytes_per_second(16000, 16, 1) = 32000 (수업 arecord -f S16_LE -r 16000)", lambda: m.bytes_per_second(16000, 16, 1) == 32000),
    ("bytes_per_second(48000, 16, 2) = 192000 (48 kHz 스테레오)", lambda: m.bytes_per_second(48000, 16, 2) == 192000),
    ("wav_size(3, 16000, 16, 1) = 96044 (수업 -d 3)", lambda: m.wav_size(3, 16000, 16, 1) == 96044),
    ("level([0, 32768, -32768, 0]) = 0.5 (음수도 크기)", lambda: m.level([0, 32768, -32768, 0]) == 0.5),
    ("to_db(0.1) = -20, to_db(0) = -inf", lambda: abs(m.to_db(0.1) + 20) < 1e-9 and m.to_db(0) == -math.inf),
    ("device_name(2, 0) = 'plughw:2,0', device_name(2, 0, False) = 'hw:2,0'",
     lambda: m.device_name(2, 0) == "plughw:2,0" and m.device_name(2, 0, False) == "hw:2,0"),
]
passed = 0
for text, test in checks:
    try:
        ok = bool(test())
    except Exception as e:
        ok, text = False, f"{text}  ({type(e).__name__}: {e})"
    passed += ok
    print(("✔ " if ok else "✘ ") + text)
print(f"결과: {passed}/{len(checks)}", "통과" if passed == len(checks) else "다시 확인")
