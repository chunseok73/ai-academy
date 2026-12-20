# 11 실습 57 확인: 여러분의 scan_secrets.py가 sample_repo에서 일부러 넣은 다섯 곳을 찾고,
# 괜찮은 것(빈 값, 127.0.0.1, 0.0.0.0, 버전 번호)은 걸지 않는지 봅니다.
#   사용: py 57_make_it_check.py [scan_secrets.py 경로]
import importlib.util
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
path = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "scan_secrets.py").resolve()
if not path.exists():
    sys.exit(f"{path.name}이 없습니다. README.md를 보고 01_show 폴더에 만드세요")
try:
    spec = importlib.util.spec_from_file_location("mine", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except SyntaxError as e:
    sys.exit(f"문법 오류 ({e.lineno}번째 줄)")

WANT = [("NOTES.md", 4, "메일"), ("NOTES.md", 5, "개인 경로"), ("app.py", 5, "비밀 값"),
        ("config.ini", 5, "비밀 값"), ("config.ini", 7, "IP")]
cases = []


def case(title, func):
    try:
        good, got = func()
    except Exception as e:  # 오류가 나도 다음 시험으로
        good, got = False, f"{type(e).__name__}: {e}"
    cases.append((title, good, got))


got = []
case("sample_repo를 훑어 결과 목록을 돌려줌", lambda: (isinstance(m.scan(HERE / "sample_repo"), list), "목록이 아님"))
try:
    got = [tuple(x) for x in m.scan(HERE / "sample_repo")]
except Exception:
    pass
for w in WANT:
    case(f"찾음 {w[0]}:{w[1]} {w[2]}", lambda w=w: (w in got, got))
case("괜찮은 것은 걸지 않음(찾은 곳이 정확히 다섯)", lambda: (len(got) == 5, [g for g in got if g not in WANT]))
case("경로와 줄 번호 순서", lambda: (got == sorted(got), got))


def clean_folder():
    with tempfile.TemporaryDirectory() as d:
        Path(d, "ok.py").write_text('KEY = ""\nURL = "http://localhost:8000"\nVERSION = "1.2.3"\n', encoding="utf-8")
        r = m.scan(d)
    return r == [], r


case("문제가 없는 폴더는 빈 목록", clean_folder)
r = subprocess.run([sys.executable, "-X", "utf8", str(path)], cwd=HERE, capture_output=True, text=True,
                   encoding="utf-8", timeout=60)
case("직접 실행하면 sample_repo를 훑고 끝남", lambda: (r.returncode == 0 and "5" in r.stdout, r.stderr[-200:]))

ok = 0
for title, good, g in cases:
    ok += good
    print(("통과 " if good else "다시 ") + title + ("" if good else f"\n     지금: {g}"))
print(f"{ok}/{len(cases)} 통과")
if r.returncode == 0:
    print("\n" + r.stdout)
