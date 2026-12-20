# 11 실습 41 확인: 여러분이 쓴 시험(test_queue_mine.py)이 진짜 TaskQueue에서는 통과하고,
# 일부러 망가뜨린 TaskQueue(돌연변이) 여섯 개에서는 실패하는지(=잡아내는지) 봅니다.
#   사용: py 41_make_it_check.py [test_queue_mine.py 경로]
import ast
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "_out" / "mutants"
mine = Path(sys.argv[1] if len(sys.argv) > 1 else HERE / "test_queue_mine.py").resolve()
SOURCE = (HERE / "mvp" / "task_queue.py").read_text(encoding="utf-8")
# (설명, 바꿀 글, 바꾼 글)
MUTANTS = [
    ("급한 것이 아니라 덜 급한 것부터 꺼냄", "key=lambda x: (-x[0], x[1])", "key=lambda x: (x[0], x[1])"),
    ("같은 급이면 나중에 온 것부터 꺼냄", "key=lambda x: (-x[0], x[1])", "key=lambda x: (-x[0], -x[1])"),
    ("빈 대기열에서 None 대신 오류", "        if not self._items:\n            return None\n", ""),
    ("같은 작업을 두 번 넣어도 받아 줌", "            raise ValueError(f\"이미 있는 작업 {task_id}\")", "            pass"),
    ("없는 작업을 지워도 True", "        return False\n\n    def __len__", "        return True\n\n    def __len__"),
    ("지운 작업이 그대로 남음", "                self._items.remove(item)\n                return True", "                return True"),
]


def run_in(folder, queue_source):
    """folder에 mvp/task_queue.py와 시험 파일을 두고 unittest 실행 -> (성공 여부, 시험 수)"""
    if folder.exists():
        shutil.rmtree(folder)
    (folder / "mvp").mkdir(parents=True)
    (folder / "mvp" / "__init__.py").write_text("", encoding="utf-8")
    (folder / "mvp" / "task_queue.py").write_text(queue_source, encoding="utf-8")
    shutil.copy(mine, folder / "test_queue_mine.py")
    r = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "test_queue_mine"], cwd=folder,
                       capture_output=True, text=True, encoding="utf-8", timeout=60)
    ran = next((int(w) for line in r.stderr.splitlines() if line.startswith("Ran ") for w in line.split()[1:2]), 0)
    return r.returncode == 0, ran


ok = 0
total = 3 + len(MUTANTS)
good = mine.exists()
print(("통과 " if good else "다시 ") + f"시험 파일이 있다 ({mine.name})")
ok += good
if good:
    try:
        ast.parse(mine.read_text(encoding="utf-8"))
    except SyntaxError as e:
        sys.exit(f"시험 파일에 문법 오류 ({e.lineno}번째 줄)")
    passed, ran = run_in(OUT / "real", SOURCE)
    print(("통과 " if ran >= 5 else "다시 ") + f"시험이 5개 이상 ({ran}개)")
    print(("통과 " if passed and ran else "다시 ") + "진짜 TaskQueue에서는 모두 통과")
    ok += (ran >= 5) + (passed and ran > 0)
    if passed and ran:
        for k, (title, old, new) in enumerate(MUTANTS, 1):
            assert old in SOURCE, title
            survived, _ = run_in(OUT / f"m{k}", SOURCE.replace(old, new, 1))
            ok += not survived
            print(("통과 " if not survived else "다시 ") + f"돌연변이 {k} 잡음: {title}")
print(f"{ok}/{total} 통과")
