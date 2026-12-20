# 11 실습 49 확인: 여러분의 env_diff.py에 작은 예제 환경들을 넣고, 직접 실행 결과도 봅니다
#   사용: py 49_make_it_check.py [env_diff.py 경로]
import importlib.util
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
path = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "env_diff.py").resolve()
if not path.exists():
    sys.exit(f"{path.name}이 없습니다. README.md를 보고 01_repro 폴더에 만드세요")
try:
    spec = importlib.util.spec_from_file_location("mine", path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
except SyntaxError as e:
    sys.exit(f"문법 오류 ({e.lineno}번째 줄)")

A = {"os": "Windows 11", "python": "3.14.5", "packages": {"fastapi": "0.168.3", "httpx": "0.29.0"},
     "ports": {"3306": True, "11434": True}}
cases = []


def case(title, a, b, want):
    try:
        got = m.diff_env(a, b)
    except Exception as e:  # 오류가 나도 다음 시험으로
        got = f"{type(e).__name__}: {e}"
    cases.append((title, got == want, got))


case("같은 환경이면 빈 목록", A, dict(A), [])
case("python 버전만 다름", A, {**A, "python": "3.12.8"}, [("python", "python", "3.14.5", "3.12.8")])
case("한쪽에만 있는 패키지는 '없음'", A, {**A, "packages": {"fastapi": "0.168.3"}},
     [("package", "httpx", "0.29.0", "없음")])
case("'없음' 값은 없는 것과 같음", {**A, "packages": {**A["packages"], "PyMySQL": "없음"}}, A, [])
case("순서: os, python, package 이름순, port",
     A, {"os": "Windows 10", "python": "3.12.8", "packages": {"httpx": "0.28.0", "fastapi": "0.115.0"},
         "ports": {"3306": False, "11434": True}},
     [("os", "os", "Windows 11", "Windows 10"), ("python", "python", "3.14.5", "3.12.8"),
      ("package", "fastapi", "0.168.3", "0.115.0"), ("package", "httpx", "0.29.0", "0.28.0"),
      ("port", "3306", True, False)])

r = None
if (HERE / "_out" / "env.json").exists():
    r = subprocess.run([sys.executable, "-X", "utf8", str(path)], cwd=HERE, capture_output=True, text=True,
                       encoding="utf-8", timeout=60)
    cases.append(("직접 실행하면 표를 찍고 끝남", r.returncode == 0 and "다른 곳" in r.stdout, r.stderr[-200:]))
else:
    cases.append(("직접 실행 (먼저 py 42_env_report.py)", False, "_out/env.json 없음"))

ok = 0
for title, good, got in cases:
    ok += good
    print(("통과 " if good else "다시 ") + title + ("" if good else f"\n     지금: {got}"))
print(f"{ok}/{len(cases)} 통과")
if r is not None and r.returncode == 0:
    print("\n" + r.stdout)
