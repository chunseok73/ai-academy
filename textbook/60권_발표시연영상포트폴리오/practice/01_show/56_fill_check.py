# 11 실습 56 확인: 채운 함수에 작은 예제를 넣어 봅니다
#   사용: py 56_fill_check.py [파일]
import importlib.util
import sys
from pathlib import Path

path = Path(sys.argv[1] if len(sys.argv) > 1 else Path(__file__).with_name("56_fill_chapters.py"))
try:
    spec = importlib.util.spec_from_file_location("filled", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except SyntaxError as e:
    sys.exit(f"아직 채우지 않은 빈칸이 있습니다 (SyntaxError, {e.lineno}번째 줄 근처)")

STEPS = [("소개", 40), ("말하기", 10), ("이동", 25), ("집기", 5), ("결과", 3600)]
cases = []
try:
    cases.append(("mmss(65) -> 1:05", m.mmss(65) == "1:05", m.mmss(65)))
    cases.append(("mmss(3725) -> 1:02:05", m.mmss(3725) == "1:02:05", m.mmss(3725)))
    lines = m.chapters(STEPS)
    want = ["0:00 소개", "0:40 말하기", "0:50 이동", "1:15 집기", "1:20 결과"]
    cases.append(("챕터 다섯 줄", lines == want, lines))
    cases.append(("to_sec('1:02:03') -> 3723", m.to_sec("1:02:03") == 3723, m.to_sec("1:02:03")))
    got = m.problems(lines, 3700)
    cases.append(("5초짜리 '집기'만 걸림", got == ["10초보다 짧음: 1:15 집기"], got))
    got2 = m.problems(["0:05 소개", "0:30 시연"], 100)
    cases.append(("0:00이 아니고 두 개뿐이면 두 가지", got2 == ["챕터가 3개보다 적음", "첫 챕터가 0:00이 아님"], got2))
except Exception as e:                      # 빈칸 때문에 실행 중 오류가 나도 결과를 보여 줌
    cases.append((f"실행 중 오류 {type(e).__name__}", False, e))
ok = 0
for title, good, got in cases:
    ok += good
    print(("통과 " if good else "다시 ") + title + ("" if good else f"  (지금: {got})"))
print(f"{ok}/6 통과")
