import json
import sqlite3
from datetime import date

from django.db import transaction
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError

from review.study_guide import PROBLEM_GUIDE_DIR, GuideError, load_guide


REVIEW_DIR = Path(__file__).resolve().parents[2]
BANK_DIR = REVIEW_DIR / "problem_bank"
INDEX_FILE = REVIEW_DIR / "curriculum_index.json"

KINDS = ("code", "choice", "short", "order")
TYPE_KEYS = ("kind", "language", "setup_sql", "choices", "answer",
             "answers", "items", "explanation")
# 문제 파일과 따로 관리하는 단계 학습 도움(review/study_guides/problems/<문제 ID>.json)
GUIDE_KEY = "study_guide"

def check_problem(name, problem):
    """유형별 필수 항목을 검사하고 유형 이름을 돌려준다. kind가 없으면 code."""
    kind = problem.get("kind", "code")
    if kind not in KINDS:
        raise CommandError(f"{name}: 알 수 없는 유형 '{kind}' (code/choice/short/order)")

    required = ["id", "topic_code", "title", "description"]
    if kind == "code":
        required += ["starter_code", "expected_output", "hints"]
    else:
        required += ["explanation"]
        required += {"choice": ["choices", "answer"],
                     "short": ["answers"],
                     "order": ["items"]}[kind]
    missing = [key for key in required if key not in problem]
    if missing:
        raise CommandError(f"{name}: 빠진 항목 {missing}")

    if kind == "code":
        language = problem.get("language", "python")
        if language not in ("python", "sql"):
            raise CommandError(f"{name}: language는 python 또는 sql")
        if "setup_sql" in problem and language != "sql":
            raise CommandError(f"{name}: setup_sql은 language가 sql일 때만 씁니다")
        if language == "sql" and "setup_sql" in problem:
            setup_sql = problem["setup_sql"]
            if not isinstance(setup_sql, str) or not setup_sql.strip():
                raise CommandError(f"{name}: setup_sql은 비어 있지 않은 문자열")
            # 브라우저와 같은 SQLite로 준비 SQL이 실행되는지 미리 확인합니다.
            connection = sqlite3.connect(":memory:")
            try:
                connection.executescript(setup_sql)
            except sqlite3.Error as error:
                raise CommandError(f"{name}: setup_sql 실행 오류: {error}") from error
            finally:
                connection.close()
    elif kind == "choice":
        choices = problem["choices"]
        if not isinstance(choices, list) or len(choices) < 2:
            raise CommandError(f"{name}: choices는 보기 2개 이상인 목록")
        answer = problem["answer"]
        if type(answer) is not int or not 1 <= answer <= len(choices):
            raise CommandError(f"{name}: answer는 1~{len(choices)} 사이 번호")
    elif kind == "short":
        answers = problem["answers"]
        if (not isinstance(answers, list) or not answers
                or not all(isinstance(a, str) and a.strip() for a in answers)):
            raise CommandError(f"{name}: answers는 빈 답 없는 허용 답 목록")
    elif kind == "order":
        items = problem["items"]
        if not isinstance(items, list) or len(items) < 2 or len(set(items)) != len(items):
            raise CommandError(f"{name}: items는 서로 다른 항목 2개 이상인 목록")
    return kind

class Command(BaseCommand):
    help = "문제 파일을 검사하고 가져올 목록을 미리 보여줍니다."
    def add_arguments(self, parser):
        parser.add_argument(
            "--offering-id",
            type=int,
            help="문제를 연결할 개설강좌 번호",
        )
        parser.add_argument(
            "--apply",
            action="store_true",
            help="미리보기 대신 DB에 실제 등록",
        )
    def handle(self, *args, **options):
        if options["apply"] and options["offering_id"] is None:
            raise CommandError("실제 등록에는 --offering-id가 필요합니다.")        
        curriculum = json.loads(INDEX_FILE.read_text(encoding="utf-8"))
        topic_codes = {
            topic["code"]
            for section in curriculum
            for unit in section["units"]
            for topic in unit["topics"]
        }

        files = sorted(BANK_DIR.glob("*.json"))
        if not files:
            raise CommandError("problem_bank 폴더에 문제 파일이 없습니다.")

        seen_ids = set()
        problems = []        
        for path in files:
            try:
                problem = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as error:
                raise CommandError(f"{path.name}: JSON 형식 오류: {error}") from error

            kind = check_problem(path.name, problem)            

            if problem["topic_code"] not in topic_codes:
                raise CommandError(f"{path.name}: 목차에 없는 소분류 코드")
            if problem["id"] in seen_ids:
                raise CommandError(f"{path.name}: 중복 문제 ID")
            seen_ids.add(problem["id"])
            problems.append(problem)            

            try:
                guide = load_guide(problem["id"])
            except (GuideError, json.JSONDecodeError) as error:
                raise CommandError(f"{problem['id']} 학습 도움: {error}") from error
            if guide is not None:
                problem[GUIDE_KEY] = guide

            self.stdout.write(
                f'{problem["topic_code"]} | {kind} | {problem["id"]} | {problem["title"]}'
                + (" | 단계 학습 도움" if guide else "")
            )

        orphans = sorted(path.stem for path in PROBLEM_GUIDE_DIR.glob("*.json") if path.stem not in seen_ids)
        if orphans:
            raise CommandError(f"문제가 없는 학습 도움 파일: {orphans}")
        guide_count = sum(1 for problem in problems if GUIDE_KEY in problem)
        self.stdout.write(self.style.SUCCESS(f"검사 완료: {len(files)}개 (단계 학습 도움 {guide_count}개)"))

        if not options["apply"]:
            self.stdout.write("미리보기만 완료했습니다. DB는 변경하지 않았습니다.")
            return

        from academy.models import Offering
        from review.models import CurriculumTopic, Exercise, Lesson

        offering = Offering.objects.select_related("course").filter(
            pk=options["offering_id"]
        ).first()
        if offering is None:
            raise CommandError("해당 번호의 개설강좌를 찾지 못했습니다.")

        added = 0
        updated = 0
        unchanged = 0
        with transaction.atomic():
            for problem in problems:
                match = next(
                    (
                        (section, unit, topic)
                        for section in curriculum
                        for unit in section["units"]
                        for topic in unit["topics"]
                        if topic["code"] == problem["topic_code"]
                    ),
                    None,
                )
                section, unit, topic_data = match

                topic, _ = CurriculumTopic.objects.get_or_create(
                    course=offering.course,
                    code=problem["topic_code"],
                    defaults={
                        "section": section["title"],
                        "unit": unit["title"].split(" ", 1)[-1],
                        "title": topic_data["title"],
                    },
                )

                lesson = Lesson.objects.filter(
                    offering=offering, topic=topic
                ).order_by("pk").first()
                if lesson is None:
                    lesson = Lesson.objects.create(
                        offering=offering,
                        topic=topic,
                        title=f'{topic.code} {topic.title} 복습',
                        lesson_date=date.today(),
                    )

                source_id = problem["id"]
                existing = Exercise.objects.filter(
                    lesson__offering=offering,
                    guidance__source_id=source_id,
                ).first()
                if existing and existing.lesson_id != lesson.pk:
                    raise CommandError(
                        f"{source_id}: 이미 다른 소분류의 수업에 등록되어 있습니다."
                    )

                if Exercise.objects.filter(
                    lesson=lesson, title=problem["title"]
                ).exclude(pk=existing.pk if existing else None).exists():
                    raise CommandError(
                        f'{source_id}: 같은 제목의 기존 문제가 있습니다. '
                        "내용을 확인한 뒤 등록하세요."
                    )

                kind = problem.get("kind", "code")
                type_info = {"kind": kind}
                for key in TYPE_KEYS[1:]:
                    if key in problem:
                        type_info[key] = problem[key]

                old_guidance = dict(existing.guidance or {}) if existing else {}
                for key in TYPE_KEYS + (GUIDE_KEY,):
                    old_guidance.pop(key, None)

                values = {
                    "title": problem["title"],
                    "description": problem["description"],
                    "starter_code": problem.get("starter_code", ""),
                    "expected_output": problem.get("expected_output", ""),
                    "guidance": {
                        **old_guidance,
                        "source_id": source_id,
                        "bank_hints": problem.get("hints", []),
                        "prerequisites": problem.get("prerequisites", []),
                        "next_use": problem.get("next_use", ""),
                        **type_info,
                        **({GUIDE_KEY: problem[GUIDE_KEY]} if GUIDE_KEY in problem else {}),
                    },
                }
                if existing:
                    changed = [
                        name for name, value in values.items()
                        if getattr(existing, name) != value
                    ]
                    if changed:
                        for name in changed:
                            setattr(existing, name, values[name])
                        existing.save(update_fields=changed)
                        updated += 1
                        self.stdout.write(f"수정됨: {source_id}")
                    else:
                        unchanged += 1
                        self.stdout.write(f"변경 없음: {source_id}")
                else:
                    Exercise.objects.create(lesson=lesson, **values)
                    added += 1

        self.stdout.write(self.style.SUCCESS(
            f"새로 등록: {added}개 / 수정: {updated}개 / 변경 없음: {unchanged}개"
        ))
