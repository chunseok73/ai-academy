import json
from io import StringIO

from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import SimpleTestCase, TestCase
from django.urls import reverse

from .management.commands.import_concept_cards import CARD_DIR, check_card
from .management.commands.import_problem_bank import BANK_DIR, check_problem
from .sql_runner import run_sql, split_statements
from .views import sql_output_hint, sql_syntax_hint


SETUP = "CREATE TABLE t (a INTEGER, b TEXT); INSERT INTO t VALUES (1, 'x;y'), (2, NULL);"


class SqlRunnerTests(SimpleTestCase):
    def test_result_format(self):
        self.assertEqual(
            run_sql(SETUP, "SELECT a, b AS 비고 FROM t;"),
            ("a | 비고\n1 | x;y\n2 | NULL", True),
        )

    def test_several_results_are_separated_by_blank_line(self):
        text, ok = run_sql(SETUP, "SELECT a FROM t; SELECT b FROM t WHERE a = 1")
        self.assertTrue(ok)
        self.assertEqual(text, "a\n1\n2\n\nb\nx;y")

    def test_semicolon_inside_string_is_not_split(self):
        self.assertEqual(len(split_statements("SELECT ';'; SELECT 1;")), 2)

    def test_sql_error(self):
        text, ok = run_sql(SETUP, "SELECT nope FROM t;")
        self.assertFalse(ok)
        self.assertIn("no such column", text)

    def test_comment_only(self):
        self.assertEqual(run_sql(SETUP, "-- 작성하세요\n"), ("", True))


class SqlHintTests(SimpleTestCase):
    expected = "이름 | 월급\n김 | 1\n이 | 2"

    def test_empty_code(self):
        self.assertIsNotNone(sql_syntax_hint("-- 여기에 작성\n"))
        self.assertIsNone(sql_syntax_hint("SELECT 1;"))

    def test_header_difference(self):
        self.assertIn("열 이름", sql_output_hint("name | salary\n김 | 1\n이 | 2", self.expected))

    def test_row_count_difference(self):
        self.assertIn("1행", sql_output_hint("이름 | 월급\n김 | 1", self.expected))

    def test_order_difference(self):
        self.assertIn("순서", sql_output_hint("이름 | 월급\n이 | 2\n김 | 1", self.expected))


class ProblemBankTests(SimpleTestCase):
    def test_every_bank_file_passes_checks(self):
        for path in sorted(BANK_DIR.glob("*.json")):
            with self.subTest(path.name):
                check_problem(path.name, json.loads(path.read_text(encoding="utf-8")))

    def test_bad_setup_sql_is_rejected(self):
        problem = {
            "id": "x", "topic_code": "2.2.1", "title": "x", "description": "x",
            "language": "sql", "setup_sql": "CREATE TABL t (a);",
            "starter_code": "", "expected_output": "a", "hints": [],
        }
        with self.assertRaises(CommandError):
            check_problem("x.json", problem)

    def test_sql_files_have_no_bom(self):
        for path in BANK_DIR.glob("*-sql-*.json"):
            with self.subTest(path.name):
                self.assertFalse(path.read_bytes().startswith(b"\xef\xbb\xbf"))


class ConceptCardFileTests(SimpleTestCase):
    def test_every_card_file_passes_checks(self):
        files = sorted(CARD_DIR.glob("*.json"))
        self.assertTrue(files)
        for path in files:
            with self.subTest(path.name):
                self.assertFalse(path.read_bytes().startswith(b"\xef\xbb\xbf"))
                check_card(path.name, json.loads(path.read_text(encoding="utf-8")))

    def test_wrong_example_output_is_rejected(self):
        card = {
            "topic_code": "2.2.1", "title": "x", "summary": "x",
            "points": [{"name": "x", "text": "x"}],
            "example": {"language": "sql", "setup_sql": SETUP,
                        "code": "SELECT a FROM t;", "output": "a\n1"},
        }
        with self.assertRaises(CommandError):
            check_card("x.json", card)
        card["example"]["output"] = "a\n1\n2"
        check_card("x.json", card)

    def test_unknown_key_is_rejected(self):
        card = {"topic_code": "2.2.1", "title": "x", "summary": "x",
                "points": [{"name": "x", "text": "x"}], "mistake": []}
        with self.assertRaises(CommandError):
            check_card("x.json", card)


class ConceptCardImportTests(TestCase):
    def setUp(self):
        from datetime import date
        from django.contrib.auth import get_user_model
        from academy.models import Course, Offering
        from .models import CurriculumTopic, Lesson

        course = Course.objects.create(code="AI", name="AI", description="x")
        self.offering = Offering.objects.create(
            course=course, name="1기", instructor_name="강사",
            start_date=date(2026, 1, 1), end_date=date(2026, 12, 31),
        )
        topic = CurriculumTopic.objects.create(
            course=course, code="2.2.1", section="DB", unit="데이터 조회",
            title="SELECT·별칭·DISTINCT",
        )
        self.lesson = Lesson.objects.create(
            offering=self.offering, topic=topic, title="2.2.1 복습", lesson_date=date(2026, 12, 1),
        )
        self.user = get_user_model().objects.create_user("staff", password="pw", is_staff=True)

    def test_apply_then_page_shows_card(self):
        out = StringIO()
        card_count = len(list(CARD_DIR.glob("*.json")))
        call_command("import_concept_cards", "--apply", "--offering-id", str(self.offering.pk), stdout=out)
        self.assertIn(f"새로 등록: {card_count}개", out.getvalue())
        out = StringIO()
        call_command("import_concept_cards", "--apply", "--offering-id", str(self.offering.pk), stdout=out)
        self.assertIn(f"변경 없음: {card_count}개", out.getvalue())

        self.client.force_login(self.user)
        url = reverse("review:lesson_detail", args=[self.lesson.pk])
        page = self.client.get(url)
        self.assertContains(page, "개념 카드 · 2.2.1")
        self.assertContains(page, "SELECT로 필요한 열만 골라 보기")
        self.assertNotContains(self.client.get(url, {"practice": "999"}), "개념 카드 ·", status_code=404)

    def test_page_without_card(self):
        self.client.force_login(self.user)
        page = self.client.get(reverse("review:lesson_detail", args=[self.lesson.pk]))
        self.assertNotContains(page, "개념 카드 ·")


class SaveCodeRedirectTests(TestCase):
    """풀이 저장·복습 완료 뒤 맨 위가 아니라 누른 문제 자리로 돌아오는지 확인합니다."""

    def setUp(self):
        from datetime import date

        from django.contrib.auth import get_user_model

        from academy.models import Course, Offering
        from .models import Exercise, Lesson

        course = Course.objects.create(code="T1", name="시험 과정", description="시험")
        offering = Offering.objects.create(
            course=course, name="시험 반", instructor_name="강사",
            start_date=date(2026, 1, 1), end_date=date(2026, 12, 31), schedule="평일",
        )
        self.lesson = Lesson.objects.create(offering=offering, title="시험 수업", lesson_date=date(2026, 1, 2))
        self.exercise = Exercise.objects.create(lesson=self.lesson, title="문제", description="설명")
        self.practice = Exercise.objects.create(
            lesson=self.lesson, title="비슷한 문제", description="설명",
            guidance={"practice_for": self.exercise.pk},
        )
        user = get_user_model().objects.create_user("staff", password="pw", is_staff=True)
        self.client.force_login(user)

    def test_save_returns_to_exercise(self):
        response = self.client.post(reverse("review:save_code", args=[self.exercise.pk]), {"code": "print(1)"})
        self.assertRedirects(
            response, f"{reverse('review:lesson_detail', args=[self.lesson.pk])}#exercise-{self.exercise.pk}",
            fetch_redirect_response=False,
        )

    def test_complete_on_practice_returns_to_exercise(self):
        response = self.client.post(
            reverse("review:save_code", args=[self.practice.pk]), {"code": "", "completion": "complete"},
        )
        self.assertRedirects(
            response,
            f"{reverse('review:lesson_detail', args=[self.lesson.pk])}?practice={self.practice.pk}#exercise-{self.practice.pk}",
            fetch_redirect_response=False,
        )

    def test_page_has_exercise_anchor(self):
        response = self.client.get(reverse("review:lesson_detail", args=[self.lesson.pk]))
        self.assertContains(response, f'<article id="exercise-{self.exercise.pk}">')
