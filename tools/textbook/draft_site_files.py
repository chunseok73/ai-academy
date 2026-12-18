# -*- coding: utf-8 -*-
"""staging/volNN.json → drafts/ 아래 문제·카드 초안.

사용:
    python tools/textbook/draft_site_files.py INPUT_DIR

- 빈칸을 완성하기·예제를 가리고 만들기 실습 → drafts/problems/<id>.json (code 문제 초안)
  Python: input() 줄을 값으로 바꾼 시작 코드, 해답 파일을 같은 값으로 실행한 예상 출력,
          원고의 힌트 목록(앞의 3개).
  SQL:    MariaDB 원본을 _mariadb에 넣어 두고 setup_sql·expected_output은 비워 둠
          (SQLite로 손으로 옮긴 뒤 review.sql_runner로 채움).
- 개념 장 → drafts/cards/<소분류>.json: 기존 카드 + 교재에서 뽑은 points·mistakes 후보.

초안의 "_check" 항목은 사람이 확인할 점이며, review/ 폴더로 옮길 때 지웁니다.
review/ 폴더와 DB는 건드리지 않습니다.
"""
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent.parent
STAGING = HERE / "staging"
DRAFTS = HERE / "drafts"
CARD_DIR = REPO / "review" / "concept_cards"

INPUT_LINE = re.compile(
    r"^(?P<indent>\s*)(?P<name>\w+)\s*=\s*(?P<conv>int|float|str)?\(?\s*input\((?P<prompt>.*?)\)\s*\)?\s*$")


def strip_marks(text):
    """원고의 **굵게**, `코드`, [[쪽:...]] 표시를 사이트 문장으로 바꿉니다."""
    text = re.sub(r"\*\*(.+?)\*\*", r"\1", text)
    text = re.sub(r"\[\[쪽:(.+?)\]\]", r"교재의 '\1'", text)
    return text.replace("`", "")


def replace_inputs(source, values):
    """x = int(input('...')) 줄을 x = 값 으로 바꿉니다. 바꾼 줄 수도 돌려줍니다."""
    values = list(values)
    out, count = [], 0
    for line in source.splitlines():
        match = INPUT_LINE.match(line)
        if match:
            value = values.pop(0) if values else ""
            conv = match.group("conv")
            literal = value if conv in ("int", "float") and value else repr(value)
            out.append(f'{match.group("indent")}{match.group("name")} = {literal}  # 입력 대신 값을 정해 둬요')
            count += 1
        else:
            out.append(line)
    return "\n".join(out) + "\n", count


def run_source(source, voldir, timeout=15):
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "vol"
        if voldir is not None and voldir.is_dir():
            shutil.copytree(voldir, work)
        else:
            work.mkdir()
        script = work / "_draft_run.py"
        script.write_text(source, encoding="utf-8")
        result = subprocess.run([sys.executable, "-I", "-X", "utf8", str(script)], cwd=work,
                                capture_output=True, text=True, encoding="utf-8", timeout=timeout)
    return result.returncode == 0, (result.stdout + result.stderr).rstrip()


def chapter_blocks(chapter):
    for section in chapter["sections"]:
        for block in section["blocks"]:
            yield section, block


def description_for(chapter):
    """실습 절의 문장과 요구사항 목록, 완성 조건 문장을 문제 설명으로 모읍니다."""
    lines = []
    for section, block in chapter_blocks(chapter):
        if section["title"].startswith("처음 상태로"):
            continue
        if block["type"] == "para" and "[[쪽:" not in block["text"] and not block["text"].startswith("**기록**"):
            lines.append(strip_marks(block["text"]))
        elif block["type"] == "list":
            lines.extend(f"{n}. {strip_marks(item)}" for n, item in enumerate(block["items"], 1))
    return "\n".join(lines)


def test_inputs(chapter):
    """{{run:경로|값}}의 값, 없으면 확인 표 첫 행의 숫자를 시험 입력으로 씁니다."""
    for _, block in chapter_blocks(chapter):
        if block["type"] == "run" and block["inputs"]:
            return block["inputs"]
    for _, block in chapter_blocks(chapter):
        if block["type"] == "table" and len(block["rows"]) > 1:
            first = block["rows"][1][0]
            if re.fullmatch(r"-?\d+(\.\d+)?", first):
                return [first]
    return []


def practice_file(chapter):
    for _, block in chapter_blocks(chapter):
        if block["type"] == "file":
            return block
    return None


def draft_problem(vol, practice, chapter, voldir):
    block = practice_file(chapter)
    number = practice["practice"].split("-")[1]
    code = practice["topic_code"]
    language = "sql" if block and block["path"].endswith(".sql") else "python"
    problem = {
        "id": f"{code}-book-{vol}-{int(number):02d}",
        "topic_code": code,
        "title": practice["title"],
        "description": description_for(chapter),
        "starter_code": "",
        "expected_output": "",
        "hints": [strip_marks(h) for h in practice["hints"][:3]],
        "prerequisites": [],
        "next_use": "",
        "_check": [],
    }
    if language == "sql":
        problem["language"] = "sql"
        problem["setup_sql"] = ""
        problem["_mariadb"] = {
            "practice": block["content"] if block else None,
            "answers": [a["content"] for a in practice["answer_files"]],
        }
        problem["_check"].append("MariaDB 문법을 SQLite로 옮기고 setup_sql·starter_code·expected_output을 채울 것")
        return problem

    inputs = test_inputs(chapter)
    source = (block or {}).get("content")
    if source is None:
        problem["_check"].append("실습 파일 내용을 못 읽음")
    else:
        starter, replaced = replace_inputs(source, inputs)
        problem["starter_code"] = starter
        if replaced:
            problem["_check"].append(f"input() {replaced}줄을 값 {inputs}로 바꿈. 설명에 이 값을 적을 것")
    answer = next((a for a in practice["answer_files"] if a["content"]), None)
    if answer is None:
        problem["_check"].append("해답 파일을 못 읽어 예상 출력이 비어 있음")
    else:
        answer_source, _ = replace_inputs(answer["content"], inputs)
        ok, output = run_source(answer_source, voldir)
        problem["expected_output"] = output
        problem["_answer"] = answer_source
        if not ok:
            problem["_check"].append("해답 실행 오류. 출력 확인")
    if source and re.search(r"^\s*(import|from)\s+(turtle|tkinter)\b", source, re.M):
        problem["_check"].append("turtle·tkinter는 브라우저에서 실행 불가 → choice/short/order로 바꿀 것")
    return problem


def table_points(table):
    """첫 열을 이름, 나머지 열을 설명으로 하는 points 후보."""
    header, *rows = table["rows"]
    points = []
    for row in rows:
        if not row or not row[0] or any(cell == "" for cell in row[1:]):
            continue  # 학습자가 채우는 빈칸 표는 건너뜀
        text = " · ".join(strip_marks(c) for c in row[1:] if c)
        points.append({"name": strip_marks(row[0]), "text": text})
    return points


def draft_cards(staging_list):
    cards = {}
    for vol, data in staging_list:
        for chapter in data["chapters"]:
            if chapter["kind"] != "concept" or not chapter["topic_code"]:
                continue
            card = cards.setdefault(chapter["topic_code"], {"from_textbook": [], "mistake_candidates": []})
            for section in chapter["sections"]:
                if not section["title"].startswith("개념과 원리"):
                    continue
                entry = {"vol": vol, "chapter": chapter["short_title"], "points": [], "paragraphs": []}
                for block in section["blocks"]:
                    if block["type"] == "table":
                        entry["points"].extend(table_points(block))
                    elif block["type"] == "para":
                        entry["paragraphs"].append(strip_marks(block["text"]))
                card["from_textbook"].append(entry)
        for chapter in data["chapters"]:
            if chapter["kind"] != "hints":
                continue
            for section in chapter["sections"]:
                if "실수" not in section["title"]:
                    continue
                for block in section["blocks"]:
                    if block["type"] == "table":
                        for row in block["rows"][1:]:
                            # 실수 표는 어느 소분류인지 원고에 없어서 권 단위 후보로만 남깁니다.
                            cards.setdefault(f"_vol{vol}-mistakes", {"mistake_candidates": []})[
                                "mistake_candidates"].append(" → ".join(strip_marks(c) for c in row))
    return cards


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    input_dir = Path(sys.argv[1])
    (DRAFTS / "problems").mkdir(parents=True, exist_ok=True)
    (DRAFTS / "cards").mkdir(parents=True, exist_ok=True)

    staging_list = []
    for path in sorted(STAGING.glob("vol*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        vol = data["meta"].get("vol", path.stem[3:])
        staging_list.append((vol, data))
        voldir = input_dir / data["meta"]["dir"] if data["meta"].get("dir") else None
        chapters = {c["title"]: c for c in data["chapters"]}
        for practice in data["practices"]:
            if practice["kind"] not in ("fill", "make"):
                continue
            if not practice["topic_code"]:
                print(f'vol{vol} 실습 {practice["practice"]}: 소분류 없음, 건너뜀')
                continue
            problem = draft_problem(vol, practice, chapters[practice["chapter"]], voldir)
            out = DRAFTS / "problems" / f'{problem["id"]}.json'
            out.write_text(json.dumps(problem, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
            print(f'{problem["id"]}: {problem["title"]} ({len(problem["_check"])}개 확인 필요)')

    for code, extra in draft_cards(staging_list).items():
        existing = CARD_DIR / f"{code}.json"
        draft = {"existing": json.loads(existing.read_text(encoding="utf-8")) if existing.exists() else None, **extra}
        (DRAFTS / "cards" / f"{code}.json").write_text(
            json.dumps(draft, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("카드 초안:", ", ".join(sorted(p.stem for p in (DRAFTS / "cards").glob("*.json"))))


if __name__ == "__main__":
    main()
