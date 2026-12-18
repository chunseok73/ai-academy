# -*- coding: utf-8 -*-
"""권 원고(volNN.txt)를 읽어 장·실습 단위로 묶은 staging JSON을 만듭니다.

사용:
    python tools/textbook/parse_volume.py INPUT_DIR [--run] [--only 02,03]

INPUT_DIR 아래에 _src/volNN.txt 와 권 폴더(@dir 이름)/practice/... 가 있어야 합니다.
--run 을 붙이면 Python 실습 파일을 실제로 실행해 출력을 함께 저장합니다
(input()에는 {{run:경로|값|값}}에 적힌 값을 차례로 넣습니다. turtle·tkinter는 건너뜀).

결과: tools/textbook/staging/volNN.json, 그리고 화면에 소분류를 못 찾은 장 목록.
DB·서버·review 폴더는 건드리지 않습니다.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGING = HERE / "staging"
TOPIC_MAP = HERE / "topic_map.json"
UNIT_MAP = HERE / "unit_map.json"

PRACTICE_RE = re.compile(r"^(?P<area>\d+) 실습 (?P<no>\d+)\s*(?P<title>.*)$")
H1_PREFIX_RE = re.compile(r"^(?P<area>\d+) (?:Python 기초|SQL|[^ ]+) (?P<title>.+)$")
NO_BROWSER = ("turtle", "tkinter", "pymysql", "pyinstaller")

RUNNER = r"""
import builtins, runpy, sys
values = sys.argv[2:]
def fake_input(prompt=''):
    value = values.pop(0) if values else ''
    print(prompt + value)
    return value
builtins.input = fake_input
sys.argv = [sys.argv[1]]
runpy.run_path(sys.argv[0], run_name='__main__')
"""


def parse_lines(text):
    """원고 문법을 블록 목록으로 바꿉니다. volgen.py의 parse와 같은 규칙."""
    meta = {"units": [], "issues": []}
    blocks = []
    lines = text.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("```"):
            j = i + 1
            while j < len(lines) and not lines[j].startswith("```"):
                j += 1
            blocks.append({"type": "code", "text": "\n".join(lines[i + 1:j])})
            i = j + 1
            continue
        s = line.strip()
        i += 1
        if not s or s.startswith("//"):
            continue
        if s.startswith("@"):
            key, _, value = s[1:].partition(" ")
            if key == "unit":
                uid, _, rest = value.partition("=")
                title, _, scope = rest.partition("|")
                meta["units"].append({"id": uid.strip(), "title": title.strip(), "scope": scope.strip()})
            elif key == "issue":
                uid, _, rest = value.partition("=")
                meta["issues"].append({"id": uid.strip(), "text": rest.strip()})
            else:
                meta[key] = value.strip()
        elif s.startswith("## "):
            blocks.append({"type": "h2", "text": s[3:].strip()})
        elif s.startswith("# "):
            blocks.append({"type": "h1", "text": s[2:].strip()})
        elif s.startswith("> "):
            blocks.append({"type": "small", "text": s[2:]})
        elif s.startswith("?? "):
            blocks.append({"type": "unverified", "text": s[3:]})
        elif s.startswith("!! "):
            blocks.append({"type": "verified", "text": s[3:]})
        elif s.startswith("|"):
            cells = [c.strip() for c in s.strip("|").split("|")]
            if cells and cells[0].startswith("@"):
                continue  # 열 너비 지정은 사이트에 필요 없음
            if blocks and blocks[-1]["type"] == "table":
                blocks[-1]["rows"].append(cells)
            else:
                blocks.append({"type": "table", "rows": [cells]})
        elif s.startswith("{{") and s.endswith("}}"):
            kind, _, arg = s[2:-2].partition(":")
            parts = arg.split("|")
            blocks.append({"type": kind, "path": parts[0], "inputs": parts[1:]})
        elif re.match(r"^\d+\. ", s):
            if blocks and blocks[-1]["type"] == "list":
                blocks[-1]["items"].append(s.split(" ", 1)[1])
            else:
                blocks.append({"type": "list", "items": [s.split(" ", 1)[1]]})
        else:
            blocks.append({"type": "para", "text": s})
    return meta, blocks


def read_file(voldir, rel):
    if voldir is None:
        return None
    path = voldir / rel
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8-sig").rstrip("\n")


def run_python(voldir, rel, inputs, timeout=15):
    """실습 파일을 임시 복사본 폴더에서 실행합니다. 원본 폴더는 바꾸지 않습니다."""
    source = read_file(voldir, rel)
    if source is None:
        return {"ok": False, "output": "(파일 없음)"}
    if any(re.search(rf"^\s*(import|from)\s+{name}\b", source, re.M) for name in NO_BROWSER):
        return {"ok": False, "output": "(브라우저·이 환경에서 실행하지 않는 모듈)", "skipped": True}
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "vol"
        shutil.copytree(voldir, work)
        result = subprocess.run(
            [sys.executable, "-I", "-X", "utf8", "-c", RUNNER, str(work / rel), *inputs],
            cwd=work, capture_output=True, text=True, encoding="utf-8", timeout=timeout,
        )
    output = (result.stdout + result.stderr).replace(str(work), "").rstrip()
    return {"ok": result.returncode == 0, "output": output}


EXTRACT_DIR = HERE / "input_extracted"


def find_volume_dir(input_dir, name):
    """권 폴더를 찾습니다. 폴더가 없고 '<권 폴더>.zip'이 있으면 input_extracted/에 풉니다."""
    if not name:
        return None
    for base in (input_dir, input_dir / "volumes"):
        if (base / name).is_dir():
            return base / name
    for base in (input_dir, input_dir / "volumes", input_dir / "zips"):
        archive = base / f"{name}.zip"
        if archive.is_file():
            target = EXTRACT_DIR / name
            if not target.is_dir():
                with zipfile.ZipFile(archive) as zf:
                    for member in zf.namelist():
                        dest = (target / member).resolve()
                        if not str(dest).startswith(str(target.resolve())):
                            raise SystemExit(f"{archive.name}: 폴더 밖을 가리키는 경로 {member}")
                    zf.extractall(target)
                # ZIP 안에 권 폴더가 한 겹 더 있으면 그 안을 씁니다.
                inner = target / name
                if inner.is_dir():
                    return inner
            inner = target / name
            return inner if inner.is_dir() else target
    return None


def classify_h1(title):
    if title.startswith("힌트와 오류 해결"):
        return "hints"
    if title.startswith("해답"):
        return "answers"
    if "빈칸을 완성하기" in title:
        return "fill"
    if "예제를 가리고 만들기" in title:
        return "make"
    return "concept"


def group(meta, blocks, voldir, do_run, topic_map, unit_map):
    """블록을 장(h1) → 절(h2)로 묶고 실습 번호별로 정리합니다.

    장의 소분류는 topic_map.json('권:장 제목')이 먼저이고, 없으면 그 장이 속한
    교재 단원(@unit의 제목과 같은 장부터 다음 단원 전까지)의 unit_map.json 후보가
    하나뿐일 때 그것을 씁니다.
    """
    unit_by_title = {u["title"]: u["id"] for u in meta["units"]}
    unit = None
    chapters = []
    intro = []
    current = None
    section = None
    for block in blocks:
        if block["type"] == "h1":
            match = H1_PREFIX_RE.match(block["text"])
            short = match.group("title") if match else block["text"]
            kind = classify_h1(block["text"])
            unit = unit_by_title.get(block["text"], unit)
            key = f'{meta.get("vol")}:{block["text"]}'
            candidates = unit_map.get(unit, []) if unit else []
            if key in topic_map:
                topic_code = topic_map[key]
            elif len(candidates) == 1 and kind in ("concept", "fill", "make"):
                topic_code = candidates[0]
            else:
                topic_code = None
            current = {
                "title": block["text"],
                "short_title": short,
                "kind": kind,
                "unit": unit if kind in ("concept", "fill", "make") else None,
                "unit_candidates": candidates if topic_code is None else [],
                "topic_code": topic_code,
                "sections": [],
            }
            chapters.append(current)
            section = None
            continue
        if block["type"] == "h2":
            match = PRACTICE_RE.match(block["text"])
            section = {
                "title": block["text"],
                "practice": f'{match.group("area")}-{match.group("no")}' if match else None,
                "blocks": [],
            }
            if current is None:
                intro.append(section)
            else:
                current["sections"].append(section)
            continue
        if block["type"] in ("file", "run", "sql"):
            block["content"] = read_file(voldir, block["path"])
            if block["type"] == "run" and do_run and voldir is not None:
                block["result"] = run_python(voldir, block["path"], block["inputs"])
        target = section["blocks"] if section else (current["sections"] if current else intro)
        if section is None and current is not None:
            section = {"title": "", "practice": None, "blocks": []}
            current["sections"].append(section)
            target = section["blocks"]
        elif section is None:
            section = {"title": "", "practice": None, "blocks": []}
            intro.append(section)
            target = section["blocks"]
        target.append(block)
    return intro, chapters


def collect_practices(chapters):
    """실습 번호마다 본문 장, 힌트, 해답을 모읍니다."""
    practices = {}
    for chapter in chapters:
        for section in chapter["sections"]:
            number = section["practice"]
            if not number:
                continue
            item = practices.setdefault(number, {
                "practice": number, "chapter": None, "kind": None, "topic_code": None,
                "title": "", "hints": [], "answer_files": [],
            })
            if chapter["kind"] in ("concept", "fill", "make") and item["chapter"] is None:
                item["chapter"] = chapter["title"]
                item["kind"] = chapter["kind"]
                item["topic_code"] = chapter["topic_code"]
                item["title"] = PRACTICE_RE.match(section["title"]).group("title")
            elif chapter["kind"] == "hints":
                for block in section["blocks"]:
                    if block["type"] == "list":
                        item["hints"].extend(block["items"])
            elif chapter["kind"] == "answers":
                for block in section["blocks"]:
                    if block["type"] in ("file", "sql") and "answers" in block["path"]:
                        if block["path"] not in [a["path"] for a in item["answer_files"]]:
                            item["answer_files"].append({"path": block["path"], "content": block.get("content")})
    return sorted(practices.values(), key=lambda p: [int(x) for x in p["practice"].split("-")])


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input_dir", type=Path)
    parser.add_argument("--run", action="store_true", help="Python 실습 파일을 실제로 실행")
    parser.add_argument("--only", help="쉼표로 구분한 권 번호 (예: 02,03)")
    args = parser.parse_args()

    topic_map = json.loads(TOPIC_MAP.read_text(encoding="utf-8")) if TOPIC_MAP.exists() else {}
    topic_map = {k: v for k, v in topic_map.items() if not k.startswith("_")}
    unit_map = json.loads(UNIT_MAP.read_text(encoding="utf-8")) if UNIT_MAP.exists() else {}
    STAGING.mkdir(exist_ok=True)
    only = set(args.only.split(",")) if args.only else None

    unmapped = []
    for src in sorted((args.input_dir / "_src").glob("vol*.txt")):
        meta, blocks = parse_lines(src.read_text(encoding="utf-8-sig"))
        vol = meta.get("vol", src.stem[3:])
        if only and vol not in only:
            continue
        voldir = find_volume_dir(args.input_dir, meta.get("dir"))
        if meta.get("dir") and voldir is None:
            print(f"{src.name}: 권 폴더 {meta['dir']} 없음 → 파일 내용·실행 결과 없이 원고만 정리")
            voldir = None
        intro, chapters = group(meta, blocks, voldir, args.run, topic_map, unit_map)
        practices = collect_practices(chapters)
        for chapter in chapters:
            if chapter["kind"] in ("concept", "fill", "make") and chapter["topic_code"] is None:
                hint = (f' (단원 {chapter["unit"]} 후보: {", ".join(chapter["unit_candidates"]) or "사이트에 없음"})'
                        if chapter["unit"] else " (단원 모름)")
                unmapped.append(f'"{vol}:{chapter["title"]}"{hint}')
        out = {"meta": meta, "intro": intro, "chapters": chapters, "practices": practices}
        (STAGING / f"vol{vol}.json").write_text(
            json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
        missing = sum(1 for c in chapters for s in c["sections"] for b in s["blocks"]
                      if b["type"] in ("file", "run", "sql") and b.get("content") is None)
        print(f"vol{vol}: 장 {len(chapters)}개, 실습 {len(practices)}개, 못 읽은 파일 참조 {missing}개")

    if unmapped:
        print("\n소분류를 정하지 않은 장 (topic_map.json에 추가 필요):")
        for key in unmapped:
            print("  ", key)


if __name__ == "__main__":
    main()
