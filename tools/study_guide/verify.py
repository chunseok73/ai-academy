"""저장된 학습 도움 파일의 실행 결과가 지금 실행한 결과와 같은지 확인합니다.

사용: python tools/study_guide/verify.py [문제ID ...]   (없으면 전부)
사이트 실행기와 같은 pandas 2.3.3 / numpy 2.2.5 환경에서 실행하세요.
"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from runner import ROOT, load_problem, run_guide  # noqa: E402
from review.study_guide import PROBLEM_GUIDE_DIR, check_guide  # noqa: E402


def main(ids):
    paths = [PROBLEM_GUIDE_DIR / f"{i}.json" for i in ids] or sorted(PROBLEM_GUIDE_DIR.glob("*.json"))
    failed = 0
    for path in paths:
        guide = json.loads(path.read_text(encoding="utf-8"))
        check_guide(path.name, guide, problem_id=path.stem)
        problems = run_guide(guide, load_problem(path.stem).get("starter_code", ""))
        for number, code, saved, actual in problems:
            failed += 1
            print(f"{path.name} 블록 {number} 결과가 달라요\n--- 코드\n{code}\n--- 저장됨\n{saved}\n--- 지금\n{actual}\n")
        print(f"{path.name}: {'통과' if not problems else '다름 ' + str(len(problems)) + '곳'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
