"""학습 도움 파일의 코드 블록을 문서 순서대로 실행해 출력을 만들거나 확인합니다.

사이트 실행기(Pyodide 0.29.3)와 같은 버전에서 돌려야 출력 모양이 같습니다.
  Python 3.13, pandas 2.3.3, numpy 2.2.5

run 값
  shared   : 문제 시작 코드를 실행한 공용 상태에서 이어서 실행(상태가 바뀜)
  isolated : 지금 공용 상태의 사본에서 실행(공용 상태는 그대로)
  starter  : 새 상태에서 문제 시작 코드만 실행한 뒤 실행
  fresh    : 아무것도 없는 새 상태에서 실행
"""
import contextlib
import copy
import io
import json
import sys
import types
import warnings
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from review.study_guide import iter_blocks  # noqa: E402

BANK_DIR = ROOT / "review" / "problem_bank"


def load_problem(problem_id):
    return json.loads((BANK_DIR / f"{problem_id}.json").read_text(encoding="utf-8"))


def _copy_state(state):
    result = {}
    for name, value in state.items():
        if isinstance(value, types.ModuleType) or name == "__builtins__":
            result[name] = value
        else:
            try:
                result[name] = copy.deepcopy(value)
            except Exception:
                result[name] = value
    return result


def _run(code, state, where):
    buffer = io.StringIO()
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        with contextlib.redirect_stdout(buffer):
            exec(compile(code, "<guide>", "exec"), state)
    if caught:
        raise RuntimeError(f"{where}: 실행 중 경고가 났어요 → {caught[0].message}")
    return buffer.getvalue().rstrip("\n")


def run_guide(guide, starter_code, fill=False):
    """run이 있는 블록을 실행합니다. fill=True면 output을 채우고, 아니면 비교해 다른 곳 목록을 돌려줍니다."""
    shared = {}
    _run(starter_code, shared, "시작 코드")
    problems = []
    for number, block in enumerate(iter_blocks(guide), 1):
        mode = block.get("run")
        if not mode:
            continue
        if mode == "shared":
            state = shared
        elif mode == "isolated":
            state = _copy_state(shared)
        elif mode == "starter":
            state = {}
            _run(starter_code, state, "시작 코드")
        else:
            state = {}
        output = _run(block["code"], state, f"블록 {number}")
        if fill:
            block["output"] = output
        elif block.get("output") != output:
            problems.append((number, block["code"], block.get("output"), output))
    return problems
