# 10 실습 116 확인: my_selftest.py가 맞는 sim_lib에는 통과하고, 고장 낸 sim_lib에는 멈추는지
# 사용: py 116_make_it_check.py [시험 파일]   (주지 않으면 이 폴더의 my_selftest.py)
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
test = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "my_selftest.py").resolve()
SRC = (HERE / "sim_lib.py").read_text(encoding="utf-8")
BROKEN = {   # 일부러 고장 낸 곳: (원래 글, 바꾼 글)
    "곡선에서 처음 방향만 씀": ("mid = h + wz * dt / 2", "mid = h"),
    "옆걸음 방향이 반대": ("y += (sin(mid) * vx + cos(mid) * vy) * dt", "y += (sin(mid) * vx - cos(mid) * vy) * dt"),
    "오른앞 바퀴 부호가 틀림": ("(vx + vy + L * wz)", "(vx - vy + L * wz)"),
    "되돌리기에서 L을 빠뜨림": ("* R / (4 * L))", "* R / 4)"),
}
RUN = "import runpy, sys; sys.path.insert(0, sys.argv[1]); runpy.run_path(sys.argv[2], run_name='__main__')"


def try_with(source):
    """source를 sim_lib.py로 둔 임시 폴더에서 시험 파일 실행 -> (끝 코드, 출력)"""
    with tempfile.TemporaryDirectory() as d:
        Path(d, "sim_lib.py").write_text(source, encoding="utf-8")
        r = subprocess.run([sys.executable, "-X", "utf8", "-c", RUN, d, str(test)], capture_output=True,
                           text=True, encoding="utf-8", timeout=60, cwd=d)
        return r.returncode, (r.stdout + r.stderr).strip().splitlines()


ok = 0
good = test.exists()
print(("통과 " if good else "다시 ") + f"시험 파일이 있다 ({test.name})")
ok += good
if good:
    code, out = try_with(SRC)
    good = code == 0 and any(line.startswith("PASS") for line in out)
    print(("통과 " if good else "다시 ") + "맞는 sim_lib에서 PASS" + ("" if good else f"  -> {out[-1] if out else '(출력 없음)'}"))
    ok += good
    for name, (a, b) in BROKEN.items():
        assert SRC.count(a) == 1, name
        code, out = try_with(SRC.replace(a, b))
        good = code != 0
        print(("통과 " if good else "다시 ") + f"고장 잡기: {name}" + ("" if good else "  -> 시험이 통과해 버림"))
        ok += good
print(f"{ok}/6 통과")
