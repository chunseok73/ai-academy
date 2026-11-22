import json
from datetime import date

from django.db import transaction
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError


REVIEW_DIR = Path(__file__).resolve().parents[2]
BANK_DIR = REVIEW_DIR / "problem_bank"
INDEX_FILE = REVIEW_DIR / "curriculum_index.json"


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

            required = ("id", "topic_code", "title", "description",
                        "starter_code", "expected_output", "hints")
            missing = [name for name in required if name not in problem]
            if missing:
                raise CommandError(f"{path.name}: 빠진 항목 {missing}")

            if problem["topic_code"] not in topic_codes:
                raise CommandError(f"{path.name}: 목차에 없는 소분류 코드")
            if problem["id"] in seen_ids:
                raise CommandError(f"{path.name}: 중복 문제 ID")
            seen_ids.add(problem["id"])
            problems.append(problem)            

            self.stdout.write(
                f'{problem["topic_code"]} | {problem["id"]} | {problem["title"]}'
            )

        self.stdout.write(self.style.SUCCESS(f"검사 완료: {len(files)}개"))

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

                values = {
                    "title": problem["title"],
                    "description": problem["description"],
                    "starter_code": problem["starter_code"],
                    "expected_output": problem["expected_output"],
                    "guidance": {
                        **((existing.guidance or {}) if existing else {}),
                        "source_id": source_id,
                        "bank_hints": problem["hints"],
                        "prerequisites": problem.get("prerequisites", []),
                        "next_use": problem.get("next_use", ""),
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
