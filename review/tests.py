import json

from django.core.management.base import CommandError
from django.test import SimpleTestCase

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
        for path in BANK_DIR.glob("2.2.1-sql-*.json"):
            with self.subTest(path.name):
                self.assertFalse(path.read_bytes().startswith(b"\xef\xbb\xbf"))
