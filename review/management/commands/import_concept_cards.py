import json
from pathlib import Path

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from review.sql_runner import run_sql


REVIEW_DIR = Path(__file__).resolve().parents[2]
CARD_DIR = REVIEW_DIR / "concept_cards"
INDEX_FILE = REVIEW_DIR / "curriculum_index.json"

CARD_KEYS = {"topic_code", "title", "summary", "points", "example", "mistakes"}
EXAMPLE_KEYS = {"language", "setup_sql", "code", "output"}


def is_text(value):
    return isinstance(value, str) and bool(value.strip())


def check_card(name, card):
    """개념 카드 파일의 항목을 검사합니다. 틀린 곳이 있으면 CommandError."""
    if not isinstance(card, dict):
        raise CommandError(f"{name}: 파일 전체가 {{ }} 객체여야 합니다")
    unknown = sorted(set(card) - CARD_KEYS)
    if unknown:
        raise CommandError(f"{name}: 알 수 없는 항목 {unknown}")
    missing = [key for key in ("topic_code", "title", "summary", "points") if key not in card]
    if missing:
        raise CommandError(f"{name}: 빠진 항목 {missing}")
    for key in ("topic_code", "title", "summary"):
        if not is_text(card[key]):
            raise CommandError(f"{name}: {key}는 비어 있지 않은 문자열")

    points = card["points"]
    if not isinstance(points, list) or not points:
        raise CommandError(f"{name}: points는 핵심 개념 1개 이상인 목록")
    for number, point in enumerate(points, 1):
        if (not isinstance(point, dict) or set(point) != {"name", "text"}
                or not is_text(point["name"]) or not is_text(point["text"])):
            raise CommandError(f"{name}: points {number}번은 name과 text만 있는 객체")

    mistakes = card.get("mistakes", [])
    if not isinstance(mistakes, list) or not all(is_text(m) for m in mistakes):
        raise CommandError(f"{name}: mistakes는 빈 문장 없는 목록")

    if "example" in card:
        example = card["example"]
        if not isinstance(example, dict):
            raise CommandError(f"{name}: example은 객체")
        unknown = sorted(set(example) - EXAMPLE_KEYS)
        if unknown:
            raise CommandError(f"{name}: example에 알 수 없는 항목 {unknown}")
        if not is_text(example.get("code")):
            raise CommandError(f"{name}: example.code는 비어 있지 않은 문자열")
        language = example.get("language", "python")
        if language not in ("python", "sql"):
            raise CommandError(f"{name}: example.language는 python 또는 sql")
        if "setup_sql" in example and language != "sql":
            raise CommandError(f"{name}: setup_sql은 language가 sql일 때만 씁니다")
        if "output" in example and not isinstance(example["output"], str):
            raise CommandError(f"{name}: example.output은 문자열")
        if language == "sql" and "output" in example:
            # 카드에 적은 결과가 실제 실행 결과와 같은지 문제와 같은 실행기로 확인합니다.
            output, ok = run_sql(example.get("setup_sql", ""), example["code"])
            if not ok:
                raise CommandError(f"{name}: 예시 SQL 실행 오류: {output}")
            if output.rstrip() != example["output"].replace("\r\n", "\n").rstrip():
                raise CommandError(
                    f"{name}: example.output이 실제 실행 결과와 다릅니다.\n실제 결과:\n{output}"
                )


class Command(BaseCommand):
    help = "개념 카드 파일을 검사하고, --apply를 붙이면 소분류에 등록합니다."

    def add_arguments(self, parser):
        parser.add_argument("--offering-id", type=int, help="카드를 연결할 개설강좌 번호")
        parser.add_argument("--apply", action="store_true", help="미리보기 대신 DB에 실제 등록")

    def handle(self, *args, **options):
        if options["apply"] and options["offering_id"] is None:
            raise CommandError("실제 등록에는 --offering-id가 필요합니다.")

        curriculum = json.loads(INDEX_FILE.read_text(encoding="utf-8"))
        topics = {
            topic["code"]: (section, unit, topic)
            for section in curriculum
            for unit in section["units"]
            for topic in unit["topics"]
        }

        files = sorted(CARD_DIR.glob("*.json"))
        if not files:
            raise CommandError("concept_cards 폴더에 카드 파일이 없습니다.")

        cards = []
        seen = set()
        for path in files:
            try:
                card = json.loads(path.read_text(encoding="utf-8"))
            except json.JSONDecodeError as error:
                raise CommandError(f"{path.name}: JSON 형식 오류: {error}") from error
            check_card(path.name, card)
            code = card["topic_code"]
            if code not in topics:
                raise CommandError(f"{path.name}: 목차에 없는 소분류 코드")
            if code in seen:
                raise CommandError(f"{path.name}: 같은 소분류의 카드가 이미 있습니다")
            seen.add(code)
            cards.append(card)
            self.stdout.write(f"{code} | {card['title']}")

        self.stdout.write(self.style.SUCCESS(f"검사 완료: {len(cards)}개"))
        if not options["apply"]:
            self.stdout.write("미리보기만 완료했습니다. DB는 변경하지 않았습니다.")
            return

        from academy.models import Offering
        from review.models import CurriculumTopic

        offering = Offering.objects.select_related("course").filter(
            pk=options["offering_id"]
        ).first()
        if offering is None:
            raise CommandError("해당 번호의 개설강좌를 찾지 못했습니다.")

        added = updated = unchanged = 0
        with transaction.atomic():
            for card in cards:
                section, unit, topic_data = topics[card["topic_code"]]
                topic, _ = CurriculumTopic.objects.get_or_create(
                    course=offering.course,
                    code=card["topic_code"],
                    defaults={
                        "section": section["title"],
                        "unit": unit["title"].split(" ", 1)[-1],
                        "title": topic_data["title"],
                    },
                )
                value = {key: card[key] for key in card if key != "topic_code"}
                if topic.concept_card == value:
                    unchanged += 1
                    self.stdout.write(f"변경 없음: {topic.code}")
                    continue
                if topic.concept_card:
                    updated += 1
                    self.stdout.write(f"수정됨: {topic.code}")
                else:
                    added += 1
                topic.concept_card = value
                topic.save(update_fields=["concept_card"])

        self.stdout.write(self.style.SUCCESS(
            f"새로 등록: {added}개 / 수정: {updated}개 / 변경 없음: {unchanged}개"
        ))
