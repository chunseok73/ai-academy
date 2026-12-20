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


class StudyGuideTests(SimpleTestCase):
    """단계 학습 도움 파일 형식과 AI 힌트 도우미를 확인합니다."""

    def setUp(self):
        from .study_guide import PROBLEM_GUIDE_DIR
        self.guide_dir = PROBLEM_GUIDE_DIR

    def test_every_guide_file_passes_checks(self):
        from .study_guide import check_guide
        files = sorted(self.guide_dir.glob("*.json"))
        self.assertTrue(files)
        for path in files:
            with self.subTest(path.name):
                self.assertFalse(path.read_bytes().startswith(b"\xef\xbb\xbf"))
                self.assertTrue((BANK_DIR / path.name).exists(), "같은 ID의 문제 파일이 있어야 합니다")
                check_guide(path.name, json.loads(path.read_text(encoding="utf-8")), problem_id=path.stem)

    def minimal(self):
        return {
            "problem_id": "x", "style": ["loops"], "runtime": "browser",
            "sections": [{"key": "implement", "steps": [{
                "title": "1단계", "signals": ["for "],
                "reveals": [{"kind": "think", "blocks": [{"type": "text", "text": "생각"}]}],
            }]}],
        }

    def test_bad_guides_are_rejected(self):
        from .study_guide import GuideError, check_guide
        check_guide("ok", self.minimal())
        broken = [
            lambda g: g["sections"].insert(0, {"key": "practice", "blocks": [{"type": "text", "text": "x"}]}),
            lambda g: g.update(style=["없는방식"]),
            lambda g: g["sections"][0]["steps"][0]["reveals"][0]["blocks"].append(
                {"type": "code", "code": "print(1)", "run": "shared"}),
            lambda g: g["sections"][0]["steps"][0].update(signals=["(unclosed"]),
            lambda g: g.update(sections=[{"key": "analysis", "blocks": [{"type": "text", "text": "x"}]}]),
        ]
        for number, breaker in enumerate(broken, 1):
            guide = self.minimal()
            breaker(guide)
            with self.subTest(number), self.assertRaises(GuideError):
                check_guide("bad", guide)

    def test_every_topic_has_a_teaching_style(self):
        from .study_guide import load_styles, style_for_topic
        styles = load_styles()
        curriculum = json.loads((BANK_DIR.parent / "curriculum_index.json").read_text(encoding="utf-8"))
        for area in curriculum:
            for unit in area["units"]:
                for topic in unit["topics"]:
                    with self.subTest(topic["code"]):
                        self.assertIn(style_for_topic(topic["code"], styles), styles["styles"])
        self.assertEqual(style_for_topic("3.4.3", styles), "pandas_sql")
        self.assertEqual(style_for_topic("3.4.1", styles), "visualization")

    def test_error_summary_reads_pyodide_traceback(self):
        from .study_guide import error_summary
        output = (
            "PythonError: Traceback (most recent call last):\n"
            '  File "/lib/python313.zip/_pyodide/_base.py", line 597, in eval_code_async\n'
            '  File "<exec>", line 3, in <module>\n'
            '  File "/lib/python3.13/site-packages/pandas/core/frame.py", line 4107, in __getitem__\n'
            "KeyError: 'calories'\n"
        )
        summary = error_summary(output, "import pandas as pd\ndf = 1\nprint(df['calories'])\n")
        self.assertEqual(summary["type"], "KeyError")
        self.assertEqual(summary["line"], 3)
        self.assertEqual(summary["source"], "print(df['calories'])")
        self.assertIn("열 이름", summary["meaning"])

    def test_step_progress_ignores_comments(self):
        from .study_guide import step_progress
        guide = json.loads((self.guide_dir / "3.4.3-book-14-40.json").read_text(encoding="utf-8"))
        code = "# df = df.drop_duplicates()\ndf = df.drop_duplicates()\ndf = df.dropna(subset=['Date'])\n"
        written = [item["written"] for item in step_progress(guide, code)]
        self.assertEqual(written[:3], [True, True, False])
        self.assertFalse(step_progress(guide, "# df.drop_duplicates()")[0]["written"])


class StudyGuidePageAndHintTests(TestCase):
    """시범 문제를 등록한 뒤 화면과 AI 학습 힌트가 단계 도움을 쓰는지 확인합니다."""
    PROBLEM_ID = "3.4.3-book-14-40"

    def setUp(self):
        from datetime import date
        from django.contrib.auth import get_user_model
        from academy.models import Course, Offering
        from .models import Exercise

        course = Course.objects.create(code="AI", name="AI", description="x")
        self.offering = Offering.objects.create(
            course=course, name="1기", instructor_name="강사",
            start_date=date(2026, 1, 1), end_date=date(2026, 12, 31),
        )
        out = StringIO()
        call_command("import_problem_bank", "--apply", "--offering-id", str(self.offering.pk), stdout=out)
        self.assertIn("단계 학습 도움 7개", out.getvalue())
        self.exercise = Exercise.objects.get(guidance__source_id=self.PROBLEM_ID)
        self.user = get_user_model().objects.create_user("staff", password="pw", is_staff=True)
        self.client.force_login(self.user)

    def test_import_again_is_unchanged(self):
        out = StringIO()
        call_command("import_problem_bank", "--apply", "--offering-id", str(self.offering.pk), stdout=out)
        self.assertIn("새로 등록: 0개 / 수정: 0개", out.getvalue())
        self.assertIn("study_guide", self.exercise.guidance)

    def test_page_shows_guide_and_hides_answer_hints(self):
        page = self.client.get(reverse("review:lesson_detail", args=[self.exercise.lesson_id]))
        self.assertContains(page, "단계별 학습 도움")
        self.assertContains(page, "1단계. 중복 데이터 확인 및 제거")
        self.assertContains(page, f'id="guide-{self.exercise.pk}-step-7"')
        self.assertContains(page, "실행 결과 (실제로 실행해 확인)")
        self.assertContains(page, ">AI 학습 힌트</button>")
        # 예전 힌트의 정답 코드 문장은 보이지 않아야 합니다.
        self.assertNotContains(page, ".mean().round(1)이에요")
        # 단계 안의 두 번째 힌트부터는 처음에 숨겨 둡니다.
        self.assertContains(page, 'data-label="필요한 개념 알아보기" hidden')

    def post_hint(self, code, status="not_run", output=""):
        data = {"code": code, "execution_status": status, "execution_output": output,
                "execution_code": code if status != "not_run" else ""}
        return self.client.post(reverse("review:request_hint", args=[self.exercise.pk]), data)

    def test_hint_without_ollama_still_guides(self):
        from unittest import mock
        import urllib.error
        with mock.patch("review.views.urllib.request.urlopen", side_effect=urllib.error.URLError("off")):
            result = self.post_hint(self.exercise.starter_code).json()
            self.assertEqual(result["situation"], "not_started")
            self.assertEqual(result["step"], 1)
            self.assertIn("ai_error", result)

            code = self.exercise.starter_code + "df = df.drop_duplicates()\ndf = df.dropna(subset=['Date'])\n"
            result = self.post_hint(code).json()
            self.assertEqual(result["situation"], "not_run")
            self.assertEqual(result["step"], 3)
            self.assertIn("3단계", result["hint"])

            error = 'Traceback (most recent call last):\n  File "<exec>", line 12, in <module>\nKeyError: \'calories\'\n'
            code = self.exercise.starter_code + "print(df['calories'])\n"
            result = self.post_hint(code, "error", error).json()
            self.assertEqual(result["situation"], "error")
            self.assertIn("KeyError", result["hint"])

            noisy = "확인용\n" + self.exercise.expected_output
            result = self.post_hint(code, "success", noisy).json()
            self.assertIn("확인용 print", result["hint"])

            result = self.post_hint(code, "success", self.exercise.expected_output).json()
            self.assertEqual(result["situation"], "correct")

    def test_hint_with_ollama_adds_ai_text(self):
        from unittest import mock
        reply = mock.MagicMock()
        reply.__enter__.return_value = reply
        with mock.patch("review.views.urllib.request.urlopen", return_value=reply), \
                mock.patch("review.views.json.load", return_value={"message": {"content": "중복을 먼저 볼까요? ```df```"}}):
            result = self.post_hint(self.exercise.starter_code).json()
        self.assertEqual(result["ai"], "중복을 먼저 볼까요?")

    def test_condition_pilot_points_to_next_step(self):
        from unittest import mock
        import urllib.error
        from .models import Exercise
        leap = Exercise.objects.get(guidance__source_id="1.2.3-book-02-14")
        page = self.client.get(reverse("review:lesson_detail", args=[leap.lesson_id]))
        self.assertContains(page, "조건 판단표")
        code = leap.starter_code + "cond_a = year % 4 == 0 and year % 100 != 0\n"
        with mock.patch("review.views.urllib.request.urlopen", side_effect=urllib.error.URLError("off")):
            result = self.client.post(reverse("review:request_hint", args=[leap.pk]), {"code": code}).json()
        self.assertEqual(result["step"], 3)

    def test_loop_pilot_trace_and_next_step(self):
        from unittest import mock
        import urllib.error
        from .models import Exercise
        loop = Exercise.objects.get(guidance__source_id="1.3.2-book-03-23")
        page = self.client.get(reverse("review:lesson_detail", args=[loop.lesson_id]))
        self.assertContains(page, "반복 회차별 변수 변화")
        code = loop.starter_code + "total = 0\nfor s in scores:\n    total += s\n"
        with mock.patch("review.views.urllib.request.urlopen", side_effect=urllib.error.URLError("off")):
            result = self.client.post(reverse("review:request_hint", args=[loop.pk]), {"code": code}).json()
        self.assertEqual(result["step"], 3)

    def test_function_pilot_skips_check_step_after_later_work(self):
        from unittest import mock
        import urllib.error
        from .models import Exercise
        func = Exercise.objects.get(guidance__source_id="1.4.2-basic-01")
        with mock.patch("review.views.urllib.request.urlopen", side_effect=urllib.error.URLError("off")):
            url = reverse("review:request_hint", args=[func.pk])
            start = self.client.post(url, {"code": func.starter_code}).json()
            self.assertEqual(start["step"], 1)
            self.assertIn("시작 코드를 그대로 실행해 보기", start["hint"])
            code = func.starter_code.replace("pass", "message = f'{greeting}, {name}님'")
            self.assertEqual(self.client.post(url, {"code": code}).json()["step"], 3)

    def test_class_pilot_page_and_error_hint(self):
        from unittest import mock
        import urllib.error
        from .models import Exercise
        bank = Exercise.objects.get(guidance__source_id="1.4.3-basic-01")
        page = self.client.get(reverse("review:lesson_detail", args=[bank.lesson_id]))
        self.assertContains(page, "객체별 상태 변화")
        error = ('Traceback (most recent call last):\n  File "<exec>", line 17, in <module>\n'
                 '  File "<exec>", line 12, in show\nAttributeError: \'BankAccount\' object has no attribute \'balance\'\n')
        with mock.patch("review.views.urllib.request.urlopen", side_effect=urllib.error.URLError("off")):
            result = self.client.post(reverse("review:request_hint", args=[bank.pk]), {
                "code": bank.starter_code, "execution_status": "error",
                "execution_output": error, "execution_code": bank.starter_code}).json()
        self.assertEqual(result["situation"], "error")
        self.assertIn("12번째 줄", result["hint"])
        self.assertIn("AttributeError", result["hint"])

    def test_numpy_and_ml_pilots_point_to_fix_steps(self):
        from unittest import mock
        import urllib.error
        from .models import Exercise
        with mock.patch("review.views.urllib.request.urlopen", side_effect=urllib.error.URLError("off")):
            arr = Exercise.objects.get(guidance__source_id="3.1.2-book-12-16")
            code = arr.starter_code + "scores = np.array([[1, 2], [3, 4]])\nprint(scores[1])\n"
            result = self.client.post(reverse("review:request_hint", args=[arr.pk]), {"code": code}).json()
            self.assertEqual(result["step"], 3)
            ml = Exercise.objects.get(guidance__source_id="6.2.3-book-27-33")
            code = ml.starter_code.replace("tp / (tp + tn)", "tp / (tp + fp)")
            result = self.client.post(reverse("review:request_hint", args=[ml.pk]), {"code": code}).json()
            self.assertEqual(result["step"], 4)
