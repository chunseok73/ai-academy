"""학습 도움 파일을 Python으로 쓰기 위한 작은 도우미들. build_*.py에서 씁니다."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from runner import load_problem, run_guide  # noqa: E402
from review.study_guide import check_guide, guide_path  # noqa: E402

VERIFIED_WITH = "Python 3.13, pandas 2.3.3, numpy 2.2.5 (사이트 실행기 Pyodide 0.29.3과 같은 버전)에서 실행해 확인했어요."


def text(value):
    return {"type": "text", "text": value}


def note(value, tone="tip"):
    return {"type": "note", "tone": tone, "text": value}


def items(*values, ordered=False):
    block = {"type": "list", "items": list(values)}
    if ordered:
        block["ordered"] = True
    return block


def code(source, language="python", run=None, caption=None):
    block = {"type": "code", "language": language, "code": source.strip("\n")}
    if run:
        block["run"] = run
        block["output"] = ""
    if caption:
        block["caption"] = caption
    return block


def table(headers, rows, caption=None):
    block = {"type": "table", "headers": headers, "rows": rows}
    if caption:
        block["caption"] = caption
    return block


def reveal(kind, *blocks, label=None):
    item = {"kind": kind, "blocks": list(blocks)}
    if label:
        item["label"] = label
    return item


def step(title, signals, *reveals):
    return {"title": title, "signals": signals, "reveals": list(reveals)}


def build_and_save(problem_id, style, sections, must_match_expected=(), runtime="browser",
                   verified_with=VERIFIED_WITH):
    """코드 블록을 실행해 결과를 채우고, 검사한 뒤 저장합니다.

    must_match_expected: 실행 결과가 문제의 예상 출력과 같아야 하는 블록 목록(최종 출력, 정답 코드)
    """
    problem = load_problem(problem_id)
    guide = {
        "problem_id": problem_id, "style": style, "runtime": runtime,
        "verified_with": verified_with, "sections": sections,
    }
    run_guide(guide, problem.get("starter_code", ""), fill=True)
    expected = problem["expected_output"].rstrip()
    for block in must_match_expected:
        if block["output"] != expected:
            raise SystemExit(f"예상 출력과 다른 결과\n{block['code']}\n---\n{block['output']}")
    check_guide("build", guide, problem_id=problem_id)
    path = guide_path(problem_id)
    path.parent.mkdir(exist_ok=True)
    path.write_text(json.dumps(guide, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"저장: {path}")
    return guide
