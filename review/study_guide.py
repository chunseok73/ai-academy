"""문제별 단계 학습 도움(study guide)의 형식 검사와 AI 힌트용 도우미.

학습 도움 파일은 review/study_guides/problems/<문제 ID>.json 에 두고,
import_problem_bank 명령이 같은 ID의 문제에 guidance["study_guide"]로 넣습니다.
형식과 작성 방법은 review/study_guides/README.md 를 보세요.
"""
import json
import re
from pathlib import Path

GUIDE_DIR = Path(__file__).with_name("study_guides")
PROBLEM_GUIDE_DIR = GUIDE_DIR / "problems"
STYLE_FILE = GUIDE_DIR / "teaching_styles.json"

# 화면에 나오는 순서. 필요 없는 칸은 빼도 되지만 순서는 바꾸지 않습니다.
SECTION_TITLES = {
    "analysis": "01. 문제 이해 및 요구사항 분석",
    "concepts": "02. 필요한 이론과 선행 개념",
    "inspect": "03. 원본 데이터 및 현재 상태 확인",
    "plan": "04. 문제 해결 순서 설계",
    "implement": "05. 단계별 직접 구현",
    "trace": "06. 내부 동작 원리 및 실행 과정",
    "verify": "07. 최종 결과 검증",
    "solution": "08. 전체 정답 코드",
    "summary": "09. 핵심 개념 및 문법 요약",
    "practice": "10. 응용문제 및 자기 점검",
}
SECTION_ORDER = list(SECTION_TITLES)

# 구현 단계 안에서 하나씩 여는 힌트 종류와 기본 이름
REVEAL_LABELS = {
    "think": "먼저 생각해 보기",
    "concept": "필요한 개념 알아보기",
    "compare": "SQL과 비교하기",
    "syntax": "기본 문법 확인하기",
    "code": "직접 작성할 코드 확인",
    "predict": "실행 전 결과 예상하기",
    "result": "실행 결과 확인하기",
    "explain": "결과 해설 및 주의사항",
}

RUNTIMES = {
    "browser": "사이트에서 바로 실행할 수 있어요.",
    "browser_extra": "사이트에서 실행하지만 추가 라이브러리를 불러와요.",
    "local": "내 PC에서 실행해야 해요.",
    "server": "DB나 웹 서버가 있어야 실행할 수 있어요.",
    "external": "외부 API나 클라우드가 있어야 실행할 수 있어요.",
    "explain_only": "실행 환경을 준비하기 어려워 검증된 결과와 과정으로 설명해요.",
}

GUIDE_KEYS = {"problem_id", "style", "runtime", "verified_with", "sections"}
BLOCK_KEYS = {
    "text": {"text"},
    "list": {"items", "ordered"},
    "code": {"language", "code", "run", "output", "caption"},
    "table": {"headers", "rows", "caption"},
    "note": {"tone", "text"},
}
CODE_LANGUAGES = {"python", "sql", "text", "bash"}
RUN_MODES = {"shared", "isolated", "starter", "fresh"}


class GuideError(ValueError):
    pass


def _text(value):
    return isinstance(value, str) and bool(value.strip())


def load_styles():
    return json.loads(STYLE_FILE.read_text(encoding="utf-8"))


def style_for_topic(topic_code, styles=None):
    """소분류 번호에 맞는 설명 방식 키. 가장 길게 맞는 앞부분(3.4.3 → 3.4 → 3)을 씁니다."""
    styles = styles or load_styles()
    parts = (topic_code or "").split(".")
    for size in range(len(parts), 0, -1):
        key = styles["topics"].get(".".join(parts[:size]))
        if key:
            return key
    return None


def _check_blocks(where, blocks):
    if not isinstance(blocks, list) or not blocks:
        raise GuideError(f"{where}: blocks는 1개 이상인 목록")
    for number, block in enumerate(blocks, 1):
        place = f"{where} 블록 {number}"
        if not isinstance(block, dict) or block.get("type") not in BLOCK_KEYS:
            raise GuideError(f"{place}: type은 {sorted(BLOCK_KEYS)} 중 하나")
        kind = block["type"]
        unknown = sorted(set(block) - BLOCK_KEYS[kind] - {"type"})
        if unknown:
            raise GuideError(f"{place}: 알 수 없는 항목 {unknown}")
        if kind in ("text", "note") and not _text(block.get("text")):
            raise GuideError(f"{place}: text는 비어 있지 않은 문자열")
        if kind == "note" and block.get("tone", "tip") not in ("tip", "warn"):
            raise GuideError(f"{place}: tone은 tip 또는 warn")
        if kind == "list":
            items = block.get("items")
            if not isinstance(items, list) or not items or not all(_text(i) for i in items):
                raise GuideError(f"{place}: items는 빈 문장 없는 목록")
        if kind == "code":
            if not _text(block.get("code")):
                raise GuideError(f"{place}: code는 비어 있지 않은 문자열")
            if block.get("language", "python") not in CODE_LANGUAGES:
                raise GuideError(f"{place}: language는 {sorted(CODE_LANGUAGES)} 중 하나")
            if "run" in block:
                if block["run"] not in RUN_MODES or block.get("language", "python") != "python":
                    raise GuideError(f"{place}: run은 python 코드에만 shared, isolated, starter, fresh 중 하나")
                if not isinstance(block.get("output"), str):
                    raise GuideError(f"{place}: run이 있으면 실제 실행 결과(output)를 넣어야 합니다")
            if "output" in block and not isinstance(block["output"], str):
                raise GuideError(f"{place}: output은 문자열")
        if kind == "table":
            headers, rows = block.get("headers"), block.get("rows")
            if not isinstance(headers, list) or not headers or not all(isinstance(h, str) for h in headers):
                raise GuideError(f"{place}: headers는 문자열 목록")
            if (not isinstance(rows, list) or not rows
                    or not all(isinstance(r, list) and len(r) == len(headers) for r in rows)
                    or not all(isinstance(c, str) for r in rows for c in r)):
                raise GuideError(f"{place}: rows는 머리글과 칸 수가 같은 문자열 목록들")


def check_guide(name, guide, problem_id=None):
    """학습 도움 파일을 검사합니다. 틀린 곳이 있으면 GuideError."""
    if not isinstance(guide, dict):
        raise GuideError(f"{name}: 파일 전체가 {{ }} 객체여야 합니다")
    unknown = sorted(set(guide) - GUIDE_KEYS)
    if unknown:
        raise GuideError(f"{name}: 알 수 없는 항목 {unknown}")
    if not _text(guide.get("problem_id")):
        raise GuideError(f"{name}: problem_id가 필요합니다")
    if problem_id is not None and guide["problem_id"] != problem_id:
        raise GuideError(f"{name}: problem_id가 파일 이름과 다릅니다")
    styles = load_styles()["styles"]
    style = guide.get("style", [])
    if not isinstance(style, list) or not style or any(s not in styles for s in style):
        raise GuideError(f"{name}: style은 teaching_styles.json에 있는 키 목록")
    if guide.get("runtime") not in RUNTIMES:
        raise GuideError(f"{name}: runtime은 {sorted(RUNTIMES)} 중 하나")
    sections = guide.get("sections")
    if not isinstance(sections, list) or not sections:
        raise GuideError(f"{name}: sections는 1개 이상인 목록")
    keys = [section.get("key") if isinstance(section, dict) else None for section in sections]
    if any(key not in SECTION_TITLES for key in keys):
        raise GuideError(f"{name}: 칸 key는 {SECTION_ORDER} 중 하나")
    if keys != sorted(set(keys), key=SECTION_ORDER.index):
        raise GuideError(f"{name}: 칸이 겹치거나 순서가 다릅니다 (순서: {SECTION_ORDER})")
    if "implement" not in keys:
        raise GuideError(f"{name}: 05 단계별 직접 구현(implement) 칸은 꼭 있어야 합니다")
    has_run = False
    for section in sections:
        key = section["key"]
        allowed = {"key", "title", "blocks"} | ({"steps"} if key == "implement" else set())
        unknown = sorted(set(section) - allowed)
        if unknown:
            raise GuideError(f"{name} {key}: 알 수 없는 항목 {unknown}")
        if "title" in section and not _text(section["title"]):
            raise GuideError(f"{name} {key}: title은 비어 있지 않은 문자열")
        if key != "implement" or "blocks" in section:
            _check_blocks(f"{name} {key}", section.get("blocks"))
        if key != "implement":
            continue
        steps = section.get("steps")
        if not isinstance(steps, list) or not steps:
            raise GuideError(f"{name} implement: steps는 1개 이상인 목록")
        for number, step in enumerate(steps, 1):
            where = f"{name} {number}단계"
            if not isinstance(step, dict) or set(step) - {"title", "signals", "reveals"}:
                raise GuideError(f"{where}: title, signals, reveals만 씁니다")
            if not _text(step.get("title")):
                raise GuideError(f"{where}: title이 필요합니다")
            signals = step.get("signals", [])
            if not isinstance(signals, list) or not all(_text(s) for s in signals):
                raise GuideError(f"{where}: signals는 정규식 문자열 목록")
            for signal in signals:
                try:
                    re.compile(signal)
                except re.error as error:
                    raise GuideError(f"{where}: 잘못된 정규식 {signal!r}: {error}") from error
            reveals = step.get("reveals")
            if not isinstance(reveals, list) or not reveals:
                raise GuideError(f"{where}: reveals는 1개 이상인 목록")
            for reveal in reveals:
                if (not isinstance(reveal, dict) or reveal.get("kind") not in REVEAL_LABELS
                        or set(reveal) - {"kind", "label", "blocks"}):
                    raise GuideError(f"{where}: reveal은 kind({sorted(REVEAL_LABELS)}), label, blocks")
                _check_blocks(f"{where} {reveal['kind']}", reveal.get("blocks"))
    for block in iter_blocks(guide):
        has_run = has_run or "run" in block
    if has_run and not _text(guide.get("verified_with")):
        raise GuideError(f"{name}: 실행해 확인한 결과가 있으면 verified_with(실행 환경)를 적어야 합니다")
    return guide


def iter_blocks(guide):
    """문서 순서대로 모든 블록을 돌려줍니다. 실행 검증 도구가 이 순서로 코드를 실행합니다."""
    for section in guide["sections"]:
        yield from section.get("blocks", [])
        for step in section.get("steps", []):
            for reveal in step["reveals"]:
                yield from reveal["blocks"]


def guide_path(problem_id):
    return PROBLEM_GUIDE_DIR / f"{problem_id}.json"


def load_guide(problem_id):
    """문제 ID에 맞는 학습 도움을 읽어 검사합니다. 없으면 None."""
    path = guide_path(problem_id)
    if not path.exists():
        return None
    guide = json.loads(path.read_text(encoding="utf-8"))
    return check_guide(path.name, guide, problem_id=problem_id)


def prepare_for_page(guide):
    """화면용으로 칸 제목과 힌트 이름을 채운 사본을 만듭니다."""
    sections = []
    for section in guide.get("sections", []):
        item = dict(section)
        item["title"] = section.get("title") or SECTION_TITLES[section["key"]]
        if "steps" in section:
            item["steps"] = []
            for number, step in enumerate(section["steps"], 1):
                reveals = [
                    {**reveal, "label": reveal.get("label") or REVEAL_LABELS[reveal["kind"]]}
                    for reveal in step["reveals"]
                ]
                item["steps"].append({**step, "number": number, "reveals": reveals})
        sections.append(item)
    return {**guide, "sections": sections, "runtime_text": RUNTIMES.get(guide.get("runtime"), "")}


# ---- AI 학습 힌트용 도우미 ---------------------------------------------------

def code_lines(code):
    """주석 줄과 빈 줄을 뺀 코드 줄."""
    return [line for line in code.replace("\r\n", "\n").split("\n")
            if line.strip() and not line.strip().startswith("#")]


def is_unchanged(code, starter):
    return code_lines(code) == code_lines(starter or "")


def implement_steps(guide):
    for section in (guide or {}).get("sections", []):
        if section.get("key") == "implement":
            return section["steps"]
    return []


def step_progress(guide, code):
    """구현 단계마다 작성했는지(신호 정규식 중 하나라도 맞는지) 표시한 목록."""
    text = "\n".join(code_lines(code))
    result = []
    for number, step in enumerate(implement_steps(guide), 1):
        signals = step.get("signals", [])
        written = bool(signals) and any(re.search(signal, text) for signal in signals)
        result.append({"number": number, "title": step["title"], "written": written, "step": step})
    # 신호가 없는 단계(확인·탐색 단계)는 뒤의 단계를 쓰기 시작했으면 지나간 것으로 봅니다.
    later_written = False
    for item in reversed(result):
        if not item["step"].get("signals") and later_written:
            item["written"] = True
        later_written = later_written or item["written"]
    return result


def first_reveal_text(step, kind):
    for reveal in step.get("reveals", []):
        if reveal["kind"] == kind:
            texts = [block["text"] for block in reveal["blocks"] if block["type"] in ("text", "note")]
            return " ".join(texts)
    return ""


ERROR_MEANINGS = {
    "NameError": ("정의되지 않은 이름을 사용했어요.", "변수나 함수 이름의 철자, 그리고 그 이름을 만드는 줄이 사용하는 줄보다 먼저 실행됐는지 확인해 보세요."),
    "KeyError": ("없는 키(열 이름)를 찾았어요.", "따옴표 안의 열 이름이 데이터의 열 이름과 대소문자까지 같은지 print(df.columns)로 확인해 보세요."),
    "AttributeError": ("그 값에는 없는 기능(속성·메서드)을 불렀어요.", "점(.) 앞 값의 자료형을 print(type(값))으로 확인해 보세요."),
    "TypeError": ("값의 자료형이 그 연산이나 함수에 맞지 않아요.", "연산에 쓰인 값들의 자료형과 함수에 넘긴 인수의 개수·순서를 확인해 보세요."),
    "ValueError": ("자료형은 맞지만 값 자체를 처리할 수 없어요.", "함수에 넘긴 값의 모양(개수, 형식)이 함수가 기대하는 것과 같은지 확인해 보세요."),
    "IndexError": ("목록의 범위를 벗어난 위치를 찾았어요.", "len()으로 길이를 확인하고, 위치 번호가 0부터 시작한다는 점을 떠올려 보세요."),
    "ZeroDivisionError": ("0으로 나누었어요.", "나누는 값이 언제 0이 되는지 확인해 보세요."),
    "ModuleNotFoundError": ("불러올 모듈을 찾지 못했어요.", "import 이름의 철자와, 사이트 실행기에서 쓸 수 있는 라이브러리인지 확인해 보세요."),
    "IndentationError": ("들여쓰기가 맞지 않아요.", "같은 블록의 줄이 같은 칸(공백 4칸 단위)에서 시작하는지 확인해 보세요."),
    "SyntaxError": ("파이썬 문법에 맞지 않는 줄이 있어요.", "괄호·따옴표가 짝이 맞는지, 줄 끝 콜론(:)이 빠지지 않았는지 확인해 보세요."),
    "UnboundLocalError": ("값을 넣기 전에 변수를 읽었어요.", "함수 안에서 그 변수에 값을 넣는 줄이 읽는 줄보다 먼저 오는지 확인해 보세요."),
}


def error_summary(output, code=""):
    """실행 오류 출력에서 오류 종류·메시지·줄 번호를 찾습니다. 못 찾으면 None."""
    lines = [line for line in output.replace("\r\n", "\n").split("\n") if line.strip()]
    found = None
    for line in reversed(lines):
        match = re.match(r"^(?:\w+\.)*(\w*(?:Error|Exception|Warning))(?::\s*(.*))?$", line.strip())
        if match:
            found = (match.group(1), (match.group(2) or "").strip())
            break
    if not found:
        return None
    error_type, message = found
    line_numbers = re.findall(r'File "<exec>", line (\d+)', output)
    line_number = int(line_numbers[-1]) if line_numbers else None
    source = ""
    if line_number:
        source_lines = code.replace("\r\n", "\n").split("\n")
        if 0 < line_number <= len(source_lines):
            source = source_lines[line_number - 1].strip()
    meaning, check = ERROR_MEANINGS.get(error_type, ("", "오류 메시지의 마지막 줄과 표시된 줄 번호를 함께 확인해 보세요."))
    return {"type": error_type, "message": message, "line": line_number,
            "source": source, "meaning": meaning, "check": check}


def first_difference(output, expected):
    """출력과 예상 출력이 처음 달라지는 줄. (줄 번호, 실제, 예상)"""
    actual = output.replace("\r\n", "\n").rstrip().split("\n")
    wanted = expected.replace("\r\n", "\n").rstrip().split("\n")
    for number in range(max(len(actual), len(wanted))):
        left = actual[number] if number < len(actual) else "(없음)"
        right = wanted[number] if number < len(wanted) else "(없음)"
        if left.rstrip() != right.rstrip():
            return number + 1, left, right
    return None
